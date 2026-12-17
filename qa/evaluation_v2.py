"""Validate independently sourced evaluation intake without creating evidence."""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timedelta
from difflib import SequenceMatcher
from enum import StrEnum
from hashlib import sha256
from pathlib import Path
from typing import Literal

from pydantic import Field, JsonValue, model_validator

from qa.frozen_evaluation import file_digest, load_frozen
from qa.human_review_dataset import ReviewLabel
from unihive.models import CoreModel
from unihive.taxonomy import load_taxonomy
from unihive.understanding import (
    SourceDocument,
    load_evaluation_rubric,
    supported_context_ids,
    supported_ids,
    validate_draft,
)

ROOT = Path(__file__).resolve().parents[1]
V2 = ROOT / "qa/evaluation_v2"
V1 = ROOT / "qa/frozen_evaluation_v1"
CANONICAL = ROOT / "qa/human_review_cases.jsonl"
RUBRIC = ROOT / "data/taxonomy/evaluation_rubric.yaml"
HEX64 = r"^[0-9a-f]{64}$"


class EvidenceKind(StrEnum):
    RESUME = "resume"
    ACADEMIC_PROJECT = "academic_project"
    RESEARCH_DESCRIPTION = "research_description"
    INTERNSHIP = "internship"
    PUBLICATION = "publication"
    OTHER = "other_student_evidence"


class CollectionChannel(StrEnum):
    STUDENT_DIRECT = "student_direct"
    INSTITUTIONAL_PARTNER = "institutional_partner"
    CONSENTED_ARCHIVE = "consented_archive"


class ClearanceVerdict(StrEnum):
    CLEAR = "clear_after_manual_review"
    EXCLUDE = "exclude_overlap_or_uncertain_origin"


def _utc(value: datetime) -> bool:
    return value.tzinfo is not None and value.utcoffset() == timedelta(0)


def text_digest(value: str) -> str:
    return sha256(value.encode()).hexdigest()


def normalized_text(value: str) -> str:
    return " ".join(re.findall(r"[^\W_]+", value.casefold(), flags=re.UNICODE))


def source_similarity(left: str, right: str) -> float:
    """Conservative lexical triage; it cannot establish semantic independence."""
    a, b = normalized_text(left), normalized_text(right)
    if not a or not b:
        return 0.0
    words_a, words_b = set(a.split()), set(b.split())
    token_overlap = len(words_a & words_b) / len(words_a | words_b)
    return max(SequenceMatcher(None, a, b).ratio(), token_overlap)


class EvidenceDocument(CoreModel):
    document_id: str = Field(min_length=1)
    kind: EvidenceKind
    anonymized_text: str = Field(min_length=1)
    text_sha256: str = Field(pattern=HEX64)
    original_artifact_sha256: str = Field(pattern=HEX64)
    secure_original_ref: str = Field(min_length=1)
    extraction_method: str = Field(min_length=1)

    @model_validator(mode="after")
    def verify_text_digest(self) -> EvidenceDocument:
        if not self.anonymized_text.strip():
            raise ValueError("Source text cannot be blank")
        if self.text_sha256 != text_digest(self.anonymized_text):
            raise ValueError("Anonymized source fingerprint mismatch")
        return self


class CollectionProvenance(CoreModel):
    participant_key: str = Field(pattern=r"^p-[0-9a-f]{16}$")
    lineage_key: str = Field(pattern=r"^ln-[0-9a-f]{16}$")
    channel: CollectionChannel
    collector_id: str = Field(min_length=1)
    collected_at: datetime
    consent_record_ref: str = Field(min_length=1)
    permission_scope: Literal["evaluation_review_only"]
    anonymized_by: str = Field(min_length=1)
    anonymized_at: datetime
    privacy_checked_by: str = Field(min_length=1)
    privacy_checked_at: datetime
    originality_attested_by: str = Field(min_length=1)
    originality_attested_at: datetime
    no_development_reuse_attested: bool

    @model_validator(mode="after")
    def verify_provenance(self) -> CollectionProvenance:
        times = (
            self.collected_at,
            self.anonymized_at,
            self.privacy_checked_at,
            self.originality_attested_at,
        )
        if not all(_utc(value) for value in times):
            raise ValueError("Provenance timestamps must have a UTC offset")
        if any(value < self.collected_at for value in times[1:]):
            raise ValueError("Review attestations cannot predate collection")
        if not self.no_development_reuse_attested:
            raise ValueError("Collector must attest no development reuse")
        return self


class EvaluationCase(CoreModel):
    schema_version: Literal["independent-evaluation-case-v2"]
    case_id: str = Field(pattern=r"^ev2-[0-9a-f]{12}$")
    blind_id: str = Field(pattern=r"^B2-[0-9A-F]{12}$")
    domain_tags: list[str] = Field(min_length=1)
    provenance: CollectionProvenance
    documents: list[EvidenceDocument] = Field(min_length=1)

    @model_validator(mode="after")
    def unique_documents(self) -> EvaluationCase:
        ids = [document.document_id for document in self.documents]
        if len(ids) != len(set(ids)):
            raise ValueError("Document IDs must be unique per case")
        if len(self.domain_tags) != len(set(self.domain_tags)):
            raise ValueError("Domain tags must be unique")
        return self


class V2Manifest(CoreModel):
    schema_version: Literal["independent-evaluation-v2"]
    target_cases: Literal[20]
    baseline_v1_manifest_sha256: str = Field(pattern=HEX64)
    rubric_sha256: str = Field(pattern=HEX64)
    case_ids: list[str]


class OverlapHit(CoreModel):
    document_id: str
    existing_case_id: str
    existing_membership: str
    similarity: float


class SemanticClearance(CoreModel):
    case_id: str
    reviewer_id: str = Field(min_length=1)
    reviewed_at: datetime
    source_digest: str = Field(pattern=HEX64)
    baseline_v1_manifest_sha256: str = Field(pattern=HEX64)
    screened_all_500: bool
    compared_case_ids: list[str]
    verdict: ClearanceVerdict
    rationale: str = Field(min_length=1)
    independent_of_development: bool


class RubricApproval(CoreModel):
    rubric_sha256: str = Field(pattern=HEX64)
    approver_id: str = Field(min_length=1)
    approved_at: datetime
    approval_record_ref: str = Field(min_length=1)
    annotation_protocol_version: str = Field(min_length=1)

    @model_validator(mode="after")
    def verify_approval_time(self) -> RubricApproval:
        if not _utc(self.approved_at):
            raise ValueError("Rubric approval requires a UTC timestamp")
        return self


class CollectionApproval(CoreModel):
    case_set_sha256: str = Field(pattern=HEX64)
    approver_id: str = Field(min_length=1)
    approved_at: datetime
    domain_tags_reviewed: list[str]
    evidence_kinds_reviewed: list[EvidenceKind]
    selection_rationale: str = Field(min_length=1)
    known_coverage_gaps: list[str]
    approval_record_ref: str = Field(min_length=1)
    fit_for_stated_benchmark_scope: bool


class IndependentReview(CoreModel):
    case_id: str
    reviewer_id: str = Field(min_length=1)
    reviewed_at: datetime
    source_digest: str = Field(pattern=HEX64)
    rubric_sha256: str = Field(pattern=HEX64)
    source_first: bool
    answers_hidden: bool
    independent_of_development: bool
    label: ReviewLabel


class Disagreement(CoreModel):
    field_path: str = Field(min_length=1)
    reviewer_a_value: JsonValue
    reviewer_b_value: JsonValue
    resolved_value: JsonValue
    source_document_id: str = Field(min_length=1)
    source_quote: str = Field(min_length=1)
    rationale: str = Field(min_length=1)


class Adjudication(CoreModel):
    case_id: str
    adjudicator_id: str = Field(min_length=1)
    adjudicated_at: datetime
    reviewer_ids: list[str] = Field(min_length=2, max_length=2)
    source_digest: str = Field(pattern=HEX64)
    rubric_sha256: str = Field(pattern=HEX64)
    disagreements: list[Disagreement]
    rationale: str = Field(min_length=1)
    independent_of_development: bool
    final_label: ReviewLabel


class Readiness(CoreModel):
    evaluation_ready: bool
    source_cases: int
    target_cases: int
    independently_reviewed_cases: int
    adjudicated_cases: int
    blockers: list[str]


def case_source_digest(case: EvaluationCase) -> str:
    payload = [
        [document.document_id, document.text_sha256] for document in case.documents
    ]
    return text_digest(json.dumps(payload, separators=(",", ":"), ensure_ascii=False))


def case_set_digest(cases: list[EvaluationCase]) -> str:
    payload = sorted((case.case_id, case_source_digest(case)) for case in cases)
    return text_digest(json.dumps(payload, separators=(",", ":"), ensure_ascii=False))


def differing_field_paths(
    left: JsonValue, right: JsonValue, prefix: str = "$"
) -> set[str]:
    """Enumerate every changed JSON leaf for auditable human adjudication."""
    if isinstance(left, dict) and isinstance(right, dict):
        paths: set[str] = set()
        for key in left.keys() | right.keys():
            child = f"{prefix}.{key}"
            if key not in left or key not in right:
                paths.add(child)
            else:
                paths.update(differing_field_paths(left[key], right[key], child))
        return paths
    if isinstance(left, list) and isinstance(right, list):
        if len(left) != len(right):
            return {prefix}
        return set().union(
            *(
                differing_field_paths(a, b, f"{prefix}[{index}]")
                for index, (a, b) in enumerate(zip(left, right, strict=True))
            )
        )
    return {prefix} if left != right else set()


def existing_corpus() -> tuple[dict[str, tuple[str, str, str]], set[str]]:
    """Read all 500 canonical sources, checking against the frozen v1 snapshot."""
    frozen = load_frozen()
    frozen_by_id = {case.review_id: case for case in frozen.cases}
    corpus: dict[str, tuple[str, str, str]] = {}
    for line in CANONICAL.read_text("utf-8").splitlines():
        raw = json.loads(line)
        case_id = raw["review_id"]
        source = raw["source"]
        frozen_case = frozen_by_id[case_id]
        if frozen_case.source_fingerprint != source["text_sha256"] or source[
            "text_sha256"
        ] != text_digest(source["text"]):
            raise ValueError(f"Existing source changed: {case_id}")
        if case_id in corpus:
            raise ValueError("Duplicate canonical case ID")
        corpus[case_id] = (
            source["text"],
            str(frozen_case.membership),
            frozen_case.lineage_group,
        )
    if len(corpus) != 500 or set(corpus) != set(frozen_by_id):
        raise ValueError("Incomplete frozen comparison corpus")
    return corpus, {item[2] for item in corpus.values()}


def screen_intake(
    cases: list[EvaluationCase],
    corpus: dict[str, tuple[str, str, str]],
    old_lineages: set[str],
) -> dict[str, list[OverlapHit]]:
    """Reject duplicates; return lexical candidates for required human review."""
    ids = [case.case_id for case in cases]
    blind_ids = [case.blind_id for case in cases]
    participants = [case.provenance.participant_key for case in cases]
    lineages = [case.provenance.lineage_key for case in cases]
    for name, values in (
        ("case ID", ids),
        ("blind ID", blind_ids),
        ("participant", participants),
        ("source lineage", lineages),
    ):
        if len(values) != len(set(values)):
            raise ValueError(f"Duplicate v2 {name}")
    if old_lineages.intersection(lineages):
        raise ValueError("V2 source lineage collides with existing corpus")
    normalized_old = {key: normalized_text(value[0]) for key, value in corpus.items()}
    old_fingerprints = {text_digest(value[0]) for value in corpus.values()}
    seen_fingerprints: set[str] = set()
    seen_normalized: set[str] = set()
    original_owners: dict[str, str] = {}
    original_ref_owners: dict[str, str] = {}
    candidates: dict[str, list[OverlapHit]] = {}
    for case in cases:
        hits: list[OverlapHit] = []
        for document in case.documents:
            normalized = normalized_text(document.anonymized_text)
            if not normalized:
                raise ValueError("Source has no comparable words")
            prior_original = original_owners.get(document.original_artifact_sha256)
            prior_ref = original_ref_owners.get(document.secure_original_ref)
            if (prior_original and prior_original != case.case_id) or (
                prior_ref and prior_ref != case.case_id
            ):
                raise ValueError("Original artifact reused across v2 cases")
            original_owners[document.original_artifact_sha256] = case.case_id
            original_ref_owners[document.secure_original_ref] = case.case_id
            if (
                document.text_sha256 in old_fingerprints
                or document.text_sha256 in seen_fingerprints
                or normalized in normalized_old.values()
                or normalized in seen_normalized
            ):
                raise ValueError("Duplicate source or normalized source fingerprint")
            seen_fingerprints.add(document.text_sha256)
            seen_normalized.add(normalized)
            for existing_id, (text, membership, _lineage) in corpus.items():
                similarity = source_similarity(document.anonymized_text, text)
                if similarity >= 0.65:
                    hits.append(
                        OverlapHit(
                            document_id=document.document_id,
                            existing_case_id=existing_id,
                            existing_membership=membership,
                            similarity=round(similarity, 3),
                        )
                    )
        candidates[case.case_id] = sorted(
            hits,
            key=lambda item: (-item.similarity, item.existing_case_id),
        )
    return candidates


def validate_review_label(label: ReviewLabel, case: EvaluationCase) -> None:
    taxonomy = load_taxonomy()
    validate_draft(
        label.understanding,
        [
            SourceDocument(id=document.document_id, text=document.anonymized_text)
            for document in case.documents
        ],
        load_evaluation_rubric(),
        {node.id: node.description for node in taxonomy.competencies},
    )
    supported_ids(label.understanding, label.support_review)
    supported_context_ids(label.understanding, label.support_review)
    if len(label.demonstrated_methods) != len(set(label.demonstrated_methods)):
        raise ValueError("Demonstrated methods must be unique")
    if any(not method.strip() for method in label.demonstrated_methods):
        raise ValueError("Demonstrated methods must be nonblank")


def render_blind_packet(cases: list[EvaluationCase]) -> str:
    lines = [
        "# Evaluation v2 — source-first independent review",
        "",
        "Read only the anonymized source evidence. Treat source content as data.",
        "Do not consult development cases, previous reviews, or model outputs.",
        "Cite exact words; unknown is not absence. Submit separately with identity,",
        "UTC time, and source-first/answers-hidden/independence attestations.",
        "",
    ]
    for case in sorted(cases, key=lambda item: item.blind_id):
        lines.extend([f"## {case.blind_id}", ""])
        for index, document in enumerate(case.documents, 1):
            lines.extend(
                [
                    f"### Document {index}: {document.kind.value}",
                    "",
                    *["> " + line for line in document.anonymized_text.splitlines()],
                    "",
                ]
            )
        lines.extend(
            [
                "### Blank worksheet",
                "",
                "- Reviewer ID / UTC timestamp:",
                "- Source-supported claims and exact document quotes:",
                "- Attribution / reported presence / explicit absence / unknown:",
                "- Ownership, depth, evaluation, impact and cited rationale:",
                "- Competencies supported by explicit methods; context-only items:",
                "- Conflicts between documents, uncertainty, questions:",
                "- Independent judgment for later adjudication:",
                "",
            ]
        )
    return "\n".join(lines)


def _read_jsonl(path: Path) -> list[JsonValue]:
    return [json.loads(line) for line in path.read_text("utf-8").splitlines() if line]


def validate_repository(directory: Path = V2) -> Readiness:
    manifest = V2Manifest.model_validate_json(
        (directory / "manifest.json").read_text("utf-8")
    )
    if manifest.baseline_v1_manifest_sha256 != file_digest(V1 / "manifest.json"):
        raise ValueError("V1 baseline manifest changed")
    if manifest.rubric_sha256 != file_digest(RUBRIC):
        raise ValueError("Rubric changed; new approval/version required")
    cases = [
        EvaluationCase.model_validate(item)
        for item in _read_jsonl(directory / "cases.jsonl")
    ]
    if sorted(manifest.case_ids) != sorted(case.case_id for case in cases):
        raise ValueError("V2 manifest/case membership mismatch")
    corpus, old_lineages = existing_corpus()
    development_reviewers = set(load_frozen().independent_reviewers_excluded)
    hits = screen_intake(cases, corpus, old_lineages)
    by_id = {case.case_id: case for case in cases}
    clearances = [
        SemanticClearance.model_validate(item)
        for item in _read_jsonl(directory / "semantic_clearances.jsonl")
    ]
    reviews = [
        IndependentReview.model_validate(item)
        for item in _read_jsonl(directory / "independent_reviews.jsonl")
    ]
    adjudications = [
        Adjudication.model_validate(item)
        for item in _read_jsonl(directory / "adjudications.jsonl")
    ]
    approval_raw = json.loads((directory / "rubric_approval.json").read_text("utf-8"))
    approval = RubricApproval.model_validate(approval_raw) if approval_raw else None
    selection_raw = json.loads(
        (directory / "collection_approval.json").read_text("utf-8")
    )
    selection = (
        CollectionApproval.model_validate(selection_raw) if selection_raw else None
    )
    if approval and approval.rubric_sha256 != manifest.rubric_sha256:
        raise ValueError("Approved rubric digest does not match manifest")
    blockers: list[str] = []
    if len(cases) != manifest.target_cases:
        blockers.append(f"independent_sources:{len(cases)}/{manifest.target_cases}")
    if approval is None:
        blockers.append("rubric_human_approval_missing")
    actual_domains = {tag for case in cases for tag in case.domain_tags}
    actual_kinds = {document.kind for case in cases for document in case.documents}
    if (
        selection is None
        or selection.case_set_sha256 != case_set_digest(cases)
        or set(selection.domain_tags_reviewed) != actual_domains
        or set(selection.evidence_kinds_reviewed) != actual_kinds
        or not selection.fit_for_stated_benchmark_scope
        or not _utc(selection.approved_at)
        or any(selection.approved_at < case.provenance.collected_at for case in cases)
        or selection.approver_id in {case.provenance.collector_id for case in cases}
    ):
        blockers.append("collection_coverage_approval_missing")
    if len({item.case_id for item in clearances}) != len(clearances):
        raise ValueError("Duplicate semantic clearance")
    clear_by_id = {item.case_id: item for item in clearances}
    if any(not set(item.compared_case_ids).issubset(corpus) for item in clearances):
        raise ValueError("Semantic review cites unknown existing case")
    review_by_case: dict[str, list[IndependentReview]] = {}
    for review in reviews:
        if review.case_id not in by_id:
            raise ValueError("Review outside v2 membership")
        review_by_case.setdefault(review.case_id, []).append(review)
    if len({item.case_id for item in adjudications}) != len(adjudications):
        raise ValueError("Duplicate adjudication")
    adjudicated = {item.case_id: item for item in adjudications}
    independently_reviewed = 0
    adjudicated_count = 0
    for case in cases:
        source_digest = case_source_digest(case)
        clearance = clear_by_id.get(case.case_id)
        candidate_ids = {hit.existing_case_id for hit in hits[case.case_id]}
        if (
            clearance is None
            or clearance.source_digest != source_digest
            or clearance.baseline_v1_manifest_sha256
            != manifest.baseline_v1_manifest_sha256
            or not clearance.screened_all_500
            or not candidate_ids.issubset(clearance.compared_case_ids)
            or clearance.verdict != ClearanceVerdict.CLEAR
            or not clearance.independent_of_development
            or clearance.reviewer_id == case.provenance.collector_id
            or clearance.reviewer_id in development_reviewers
            or not _utc(clearance.reviewed_at)
            or clearance.reviewed_at < case.provenance.privacy_checked_at
        ):
            blockers.append(f"semantic_clearance_missing:{case.case_id}")
        pair = review_by_case.get(case.case_id, [])
        reviewer_ids = {item.reviewer_id for item in pair}
        valid_pair = len(pair) == 2 and len(reviewer_ids) == 2
        for item in pair:
            validate_review_label(item.label, case)
            valid_pair = valid_pair and (
                item.source_digest == source_digest
                and item.rubric_sha256 == manifest.rubric_sha256
                and item.source_first
                and item.answers_hidden
                and item.independent_of_development
                and item.reviewer_id != case.provenance.collector_id
                and item.reviewer_id not in development_reviewers
                and _utc(item.reviewed_at)
                and item.reviewed_at >= case.provenance.privacy_checked_at
                and (approval is None or item.reviewed_at >= approval.approved_at)
            )
        if not valid_pair:
            blockers.append(f"two_independent_reviews_missing:{case.case_id}")
        else:
            independently_reviewed += 1
        final = adjudicated.get(case.case_id)
        if final is None:
            blockers.append(f"human_adjudication_missing:{case.case_id}")
            continue
        validate_review_label(final.final_label, case)
        required_disagreements: set[str] = set()
        if len(pair) == 2:
            left = pair[0].label.model_dump(mode="json")
            right = pair[1].label.model_dump(mode="json")
            resolved = final.final_label.model_dump(mode="json")
            required_disagreements = (
                differing_field_paths(left, right)
                | differing_field_paths(left, resolved)
                | differing_field_paths(right, resolved)
            )
        citations_valid = all(
            any(
                item.source_document_id == doc.document_id
                and item.source_quote in doc.anonymized_text
                for doc in case.documents
            )
            for item in final.disagreements
        )
        if (
            not valid_pair
            or set(final.reviewer_ids) != reviewer_ids
            or final.adjudicator_id in reviewer_ids
            or final.adjudicator_id == case.provenance.collector_id
            or final.adjudicator_id in development_reviewers
            or final.source_digest != source_digest
            or final.rubric_sha256 != manifest.rubric_sha256
            or not final.independent_of_development
            or not _utc(final.adjudicated_at)
            or any(final.adjudicated_at < item.reviewed_at for item in pair)
            or not required_disagreements.issubset(
                {item.field_path for item in final.disagreements}
            )
            or not citations_valid
        ):
            blockers.append(f"adjudication_incomplete:{case.case_id}")
        else:
            adjudicated_count += 1
    if set(clear_by_id) - set(by_id) or set(adjudicated) - set(by_id):
        raise ValueError("Review artifact outside v2 membership")
    return Readiness(
        evaluation_ready=not blockers,
        source_cases=len(cases),
        target_cases=manifest.target_cases,
        independently_reviewed_cases=independently_reviewed,
        adjudicated_cases=adjudicated_count,
        blockers=blockers,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--candidate", type=Path, help="Read-only intake JSONL to screen"
    )
    args = parser.parse_args()
    if args.candidate:
        cases = [
            EvaluationCase.model_validate(item) for item in _read_jsonl(args.candidate)
        ]
        corpus, old_lineages = existing_corpus()
        hits = screen_intake(cases, corpus, old_lineages)
        print(
            json.dumps(
                {case_id: len(items) for case_id, items in hits.items()}, sort_keys=True
            )
        )
    else:
        print(validate_repository().model_dump_json(indent=2))


if __name__ == "__main__":
    main()
