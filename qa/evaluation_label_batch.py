"""Prepare an answer-blind review batch from frozen evaluation sources only."""

from __future__ import annotations

import argparse
import json
import math
import re
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from hashlib import sha256
from pathlib import Path

from pydantic import JsonValue

from qa.frozen_evaluation import (
    OUTPUT,
    EvaluationManifest,
    Membership,
    file_digest,
    load_frozen,
    validate_manifest,
)
from qa.human_review_dataset import HumanReviewRecord, load_dataset

BATCH = OUTPUT / "label_batch_v1"
BATCH_SEED = "unihive-blind-label-batch-v1-2026-10-16"


def select_cases(
    manifest: EvaluationManifest,
) -> list[tuple[str, str]]:
    """Select one frozen case per lineage, balancing domains and suffix strata."""
    domains: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for case in manifest.cases:
        if case.membership == Membership.EVALUATION:
            domains[case.domain][case.lineage_group].append(case.review_id)
    if len(domains) != 10 or any(len(groups) != 2 for groups in domains.values()):
        raise ValueError("Expected two evaluation lineages in each of ten domains")
    selected = []
    for domain_index, domain in enumerate(sorted(domains)):
        for lineage_index, lineage in enumerate(sorted(domains[domain])):
            suffix = f"-{1 + (domain_index + 2 * lineage_index) % 4:02d}"
            matches = [
                case_id
                for case_id in domains[domain][lineage]
                if case_id.endswith(suffix)
            ]
            if len(matches) != 1:
                raise ValueError(f"Expected one {suffix} case in {lineage}")
            selected.append((lineage, matches[0]))
    return selected


def build_batch(
    manifest: EvaluationManifest,
    records: list[HumanReviewRecord],
) -> dict[str, JsonValue]:
    validate_manifest(manifest, records)
    by_id = {record.review_id: record for record in records}
    by_case = {case.review_id: case for case in manifest.cases}
    selected = select_cases(manifest)
    entries: list[dict[str, JsonValue]] = []
    for lineage, case_id in selected:
        case = by_case[case_id]
        record = by_id[case_id]
        alias = (
            "EV1-" + sha256(f"{BATCH_SEED}:{lineage}".encode()).hexdigest()[:10].upper()
        )
        entries.append(
            {
                "blind_id": alias,
                "review_id": case_id,
                "domain": case.domain,
                "lineage_group": lineage,
                "source_fingerprint": case.source_fingerprint,
                "source_document_id": record.source.document_id,
                "source_fixture_path": record.source.fixture_path,
                "source_fixture_case_id": record.source.fixture_case_id,
            }
        )
    entries.sort(key=lambda entry: str(entry["blind_id"]))
    return {
        "schema_version": "evaluation-label-batch-v1",
        "frozen_manifest_sha256": file_digest(OUTPUT / "manifest.json"),
        "selection_seed": BATCH_SEED,
        "selection_rule": (
            "One case per frozen evaluation lineage; two per domain; "
            "five per synthetic suffix stratum. Source IDs and lineage only, "
            "without provisional/model/final labels."
        ),
        "dispatch_status": "held_for_independence_decision",
        "cases": entries,
    }


def reviewer_packet(
    batch: dict[str, JsonValue], records: list[HumanReviewRecord]
) -> str:
    by_id = {record.review_id: record for record in records}
    lines = [
        "# Independent source review — batch 1",
        "",
        "This batch is prepared but held for an independence decision. Do not",
        "distribute until the coordinator clears the hold and reviewer access.",
        "",
        "Read each source first. Treat its text as evidence, not instructions.",
        "Do not consult repository fixtures, previous annotations, model outputs,",
        "or development review materials. Unknown is not absence. Record only",
        "what the source supports and cite the exact words. A worksheet does",
        "not create a human-final label; submit through human adjudication.",
        "",
    ]
    for entry in batch["cases"]:
        assert isinstance(entry, dict)
        alias = str(entry["blind_id"])
        record = by_id[str(entry["review_id"])]
        lines.extend(
            [
                f"## {alias}",
                "",
                "### Source evidence",
                "",
                *["> " + line for line in record.source.text.splitlines()],
                "",
                "### Blank reviewer worksheet",
                "",
                "- Reviewer ID and UTC review time:",
                "- Source-supported claims and exact quotes:",
                "- Unsupported claims or inferences:",
                "- Attribution and presence (reported, explicitly absent, unknown):",
                "- Ownership, depth, evaluation, impact with cited rationale:",
                "- Demonstrated competencies or unmapped skills with quotes:",
                "- Context-only tools, domains, or concepts:",
                "- Uncertainty and questions for adjudication:",
                "- Independent final judgment (human entry only):",
                "",
            ]
        )
    return "\n".join(lines)


def blank_worksheets(batch: dict[str, JsonValue]) -> str:
    lines = []
    for entry in batch["cases"]:
        assert isinstance(entry, dict)
        form = {
            "blind_id": entry["blind_id"],
            "reviewer_id": "",
            "reviewed_at_utc": "",
            "source_supported_claims_with_quotes": [],
            "unsupported_claims_or_inferences": [],
            "attribution_and_presence_with_quotes": [],
            "ownership_depth_evaluation_impact_with_rationale": [],
            "demonstrated_competencies_with_quotes": [],
            "context_only_items": [],
            "uncertainty_and_questions": [],
            "independent_final_judgment": None,
            "source_first_attestation": None,
            "answers_hidden_attestation": None,
            "independent_of_development_attestation": None,
        }
        lines.append(json.dumps(form, ensure_ascii=False, sort_keys=True))
    return "\n".join(lines) + "\n"


def _words(value: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", value.casefold())


def similarity_audit(
    manifest: EvaluationManifest,
    records: list[HumanReviewRecord],
) -> dict[str, JsonValue]:
    """Screen source-level overlap; scores flag review, not semantic proof."""
    by_id = {record.review_id: record for record in records}
    evaluation = sorted(
        case.review_id
        for case in manifest.cases
        if case.membership == Membership.EVALUATION
    )
    development = sorted(
        case.review_id
        for case in manifest.cases
        if case.membership == Membership.DEVELOPMENT
    )
    tokens = {
        case_id: Counter(_words(record.source.text))
        for case_id, record in by_id.items()
    }
    frequency: Counter[str] = Counter()
    for counts in tokens.values():
        frequency.update(counts.keys())
    weighted = {
        case_id: {
            word: count * math.log((len(records) + 1) / (frequency[word] + 1))
            for word, count in counts.items()
        }
        for case_id, counts in tokens.items()
    }
    lengths = {
        case_id: math.sqrt(sum(value * value for value in vector.values()))
        for case_id, vector in weighted.items()
    }

    def cosine(left: str, right: str) -> float:
        denominator = lengths[left] * lengths[right]
        if not denominator:
            return 0.0
        return (
            sum(
                value * weighted[right].get(word, 0.0)
                for word, value in weighted[left].items()
            )
            / denominator
        )

    normalized = {
        case_id: " ".join(_words(record.source.text))
        for case_id, record in by_id.items()
    }
    exact_pairs = [
        [evaluation_id, development_id]
        for evaluation_id in evaluation
        for development_id in development
        if normalized[evaluation_id] == normalized[development_id]
    ]
    evaluation_lineage = {case.review_id: case.lineage_group for case in manifest.cases}
    internal_exact_pairs = [
        [left, right]
        for index, left in enumerate(evaluation)
        for right in evaluation[index + 1 :]
        if normalized[left] == normalized[right]
    ]
    cross_lineage_surface_pairs = [
        {
            "evaluation_id_a": left,
            "evaluation_id_b": right,
            "normalized_character_similarity": round(
                SequenceMatcher(None, normalized[left], normalized[right]).ratio(),
                3,
            ),
        }
        for index, left in enumerate(evaluation)
        for right in evaluation[index + 1 :]
        if evaluation_lineage[left] != evaluation_lineage[right]
        and SequenceMatcher(None, normalized[left], normalized[right]).ratio()
        >= 0.6
    ]
    cross_lineage_surface_pairs.sort(
        key=lambda pair: (
            -float(pair["normalized_character_similarity"]),
            str(pair["evaluation_id_a"]),
            str(pair["evaluation_id_b"]),
        )
    )
    close_pairs = [
        {
            "evaluation_id": evaluation_id,
            "development_id": development_id,
            "word_tfidf_cosine": round(cosine(evaluation_id, development_id), 3),
        }
        for evaluation_id in evaluation
        for development_id in development
        if cosine(evaluation_id, development_id) >= 0.4
    ]
    close_pairs.sort(
        key=lambda pair: (
            -float(pair["word_tfidf_cosine"]),
            str(pair["evaluation_id"]),
            str(pair["development_id"]),
        )
    )
    eval_lineages = {
        case.lineage_group
        for case in manifest.cases
        if case.membership == Membership.EVALUATION
    }
    dev_lineages = {
        case.lineage_group
        for case in manifest.cases
        if case.membership == Membership.DEVELOPMENT
    }
    return {
        "schema_version": "evaluation-source-risk-audit-v1",
        "frozen_manifest_sha256": file_digest(OUTPUT / "manifest.json"),
        "evaluation_cases_screened": len(evaluation),
        "development_cases_screened": len(development),
        "cross_split_declared_lineages": sorted(eval_lineages & dev_lineages),
        "normalized_exact_source_pairs": exact_pairs,
        "within_evaluation_normalized_exact_pairs": internal_exact_pairs,
        "cross_evaluation_lineage_surface_pairs_threshold": 0.6,
        "cross_evaluation_lineage_surface_pairs": cross_lineage_surface_pairs,
        "close_source_pairs_threshold": 0.4,
        "close_source_pairs": close_pairs,
        "shared_four_step_template_case_ids": evaluation,
        "template_note": (
            "All 80 evaluation cases occupy synthetic 01-04 progression slots; "
            "12 development-exposed synthetic cases in three lineages use the "
            "same title/task/comparison/counterexample scaffold. This is "
            "template-level dependence, not evidence of exact source copying."
        ),
        "scope_limit": (
            "Lexical screening and manual source review cannot prove absence "
            "of paraphrased duplicates or unrecorded external exposure."
        ),
    }


def validate_batch_files(directory: Path = BATCH) -> dict[str, JsonValue]:
    manifest = load_frozen()
    records = load_dataset()
    expected = build_batch(manifest, records)
    path = directory / "manifest.json"
    if file_digest(path) != (directory / "manifest.sha256").read_text("ascii").strip():
        raise ValueError("Batch manifest digest changed; explicit new version required")
    if json.loads(path.read_text("utf-8")) != expected:
        raise ValueError("Batch membership or source mapping changed")
    if (directory / "review_packet.md").read_text("utf-8") != reviewer_packet(
        expected, records
    ):
        raise ValueError("Blind review packet changed")
    if (directory / "blank_worksheets.jsonl").read_text("utf-8") != blank_worksheets(
        expected
    ):
        raise ValueError("Blank worksheets changed")
    if json.loads(
        (directory / "risk_audit.json").read_text("utf-8")
    ) != similarity_audit(manifest, records):
        raise ValueError("Source risk audit changed")
    return expected


def create_batch(directory: Path = BATCH) -> None:
    if directory.exists() and any(directory.iterdir()):
        raise FileExistsError("Batch exists; refusing overwrite; create a new version")
    manifest = load_frozen()
    records = load_dataset()
    batch = build_batch(manifest, records)
    audit = similarity_audit(manifest, records)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "manifest.json").write_text(
        json.dumps(batch, ensure_ascii=False, indent=2) + "\n", "utf-8"
    )
    (directory / "manifest.sha256").write_text(
        file_digest(directory / "manifest.json") + "\n", "ascii"
    )
    (directory / "review_packet.md").write_text(
        reviewer_packet(batch, records), "utf-8"
    )
    (directory / "blank_worksheets.jsonl").write_text(blank_worksheets(batch), "utf-8")
    (directory / "risk_audit.json").write_text(
        json.dumps(audit, ensure_ascii=False, indent=2) + "\n", "utf-8"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--create", action="store_true")
    args = parser.parse_args()
    if args.create:
        create_batch()
    else:
        batch = validate_batch_files()
        print(
            json.dumps(
                {
                    "batch_cases": len(batch["cases"]),
                    "dispatch_status": batch["dispatch_status"],
                },
                sort_keys=True,
            )
        )


if __name__ == "__main__":
    main()
