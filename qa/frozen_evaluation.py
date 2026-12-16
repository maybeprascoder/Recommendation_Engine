"""Freeze lineage-level evaluation membership without creating gold labels.

The snapshot is historical evidence, not a claim that unobserved exposure never
happened. Reviewers receive sources and blank worksheets only.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from datetime import datetime
from enum import StrEnum
from hashlib import sha256
from pathlib import Path

from pydantic import Field, JsonValue

from qa.human_review_dataset import DATASET_PATH, HumanReviewRecord, load_dataset
from unihive.models import CoreModel

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "qa/frozen_evaluation_v1"
MANIFEST = OUTPUT / "manifest.json"
SEED = "unihive-evaluation-v1-2026-10-16"
LINEAGES_PER_DOMAIN = 2


class Membership(StrEnum):
    EVALUATION = "evaluation"
    DEVELOPMENT = "development_exposed"
    RESERVE = "unassigned_reserve"


class ExposureEvidence(CoreModel):
    path: str
    sha256: str
    kind: str


class FrozenCase(CoreModel):
    review_id: str
    domain: str
    lineage_group: str
    source_fingerprint: str
    immutable_sha256: str
    preserved_final_review_sha256: str | None
    membership: Membership
    split: str
    exposure_status: str
    direct_exposure: list[ExposureEvidence]
    exposed_lineage_members: list[str]


class EvaluationManifest(CoreModel):
    schema_version: str = "frozen-evaluation-v1"
    frozen_on: str = "2026-10-16"
    selection_seed: str = SEED
    lineages_per_domain: int = LINEAGES_PER_DOMAIN
    exposure_scope: str = (
        "Repository QA receipts and manifests, local data/reviews artifacts, "
        "and case-specific Python references in qa/tests/src. Generic schema "
        "validation and shared fixture availability are not semantic calibration. "
        "External/private activity and semantic relatives under other lineage "
        "names are unknown. No-recorded-exposure does not mean untouched."
    )
    independent_reviewers_excluded: list[str]
    cases: list[FrozenCase]


class IndependentReview(CoreModel):
    review_id: str
    reviewer_id: str = Field(min_length=1)
    reviewed_at: datetime
    final_label_sha256: str
    manifest_sha256: str
    source_first: bool
    answers_hidden: bool
    independent_of_development: bool


def digest(value: JsonValue) -> str:
    return sha256(
        json.dumps(
            value, sort_keys=True, ensure_ascii=False, separators=(",", ":")
        ).encode("utf-8")
    ).hexdigest()


def content_digest(record: HumanReviewRecord) -> str:
    payload = record.model_dump(mode="json")
    payload.pop("human_review")
    payload["leakage_control"].pop("split")
    return digest(payload)


def file_digest(path: Path) -> str:
    # Portable across Git LF/CRLF checkout conversion.
    return sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def _is_training_partition_metadata(
    path: Path, payload: JsonValue, root: Path, records: list[HumanReviewRecord]
) -> bool:
    """Ignore only the known Stage 6 partition schema, which has no answer fields."""
    if path.relative_to(root).as_posix() != "qa/training_dataset_v1/manifest.json":
        return False
    if (
        not isinstance(payload, dict)
        or payload.get("schema_version") != "training-partition-v1"
    ):
        return False
    # CoreModel forbids extra fields. A prediction, label, or diagnostic added
    # to this file therefore makes it an exposure artifact again.
    from qa.training_dataset import (
        SEED as TRAINING_SEED,
    )
    from qa.training_dataset import (
        PartitionManifest,
        validate_partition,
    )

    try:
        partition = PartitionManifest.model_validate(payload)
        validate_partition(partition)
    except ValueError:
        return False
    by_id = {record.review_id: record for record in records}
    if (
        partition.selection_seed != TRAINING_SEED
        or len(partition.cases) != len(records)
        or {case.review_id for case in partition.cases} != set(by_id)
    ):
        return False
    hashes = (
        partition.canonical_sha256,
        partition.v1_manifest_sha256,
        partition.v2_cases_sha256,
        partition.rubric_sha256,
        partition.taxonomy_sha256,
        partition.understanding_prompt_sha256,
        partition.support_review_prompt_sha256,
    )
    if any(
        len(value) != 64 or any(ch not in "0123456789abcdef" for ch in value)
        for value in hashes
    ):
        return False
    for case in partition.cases:
        record = by_id[case.review_id]
        if (
            case.domain != record.review_domain
            or case.lineage_group != record.leakage_control.lineage_group
            or case.source_fingerprint != record.source.text_sha256
            or case.source_fixture
            != f"{record.source.fixture_path}#{record.source.fixture_case_id}"
            or case.canonical_split != record.leakage_control.split
            or case.review_status not in ("pending", "adjudicated")
            or case.exposure_status
            not in ("previously_exposed", "no_recorded_exposure_within_audit_scope")
            or case.reviewer_id
            not in (None, record.human_review.reviewer_id)
            or (
                case.final_label_sha256 is not None
                and (
                    len(case.final_label_sha256) != 64
                    or any(
                        ch not in "0123456789abcdef"
                        for ch in case.final_label_sha256
                    )
                )
            )
        ):
            return False
    return True


def discover_exposure(
    records: list[HumanReviewRecord],
    root: Path = ROOT,
) -> dict[str, list[ExposureEvidence]]:
    """Index attempts (including failures), source matches, and targeted tests.

    Frozen snapshots/packets and canonical fixtures are deliberately excluded:
    their mere existence is not evidence of a model diagnostic. Historical
    exposure is retained by the frozen manifest even if artifacts later vanish.
    """
    by_id = {r.review_id: r for r in records}
    by_text = {r.source.text: r.review_id for r in records}
    by_hash = {r.source.text_sha256: r.review_id for r in records}
    found: dict[str, list[ExposureEvidence]] = {r.review_id: [] for r in records}

    def add(path: Path, ids: set[str], kind: str) -> None:
        if ids:
            evidence = ExposureEvidence(
                path=path.relative_to(root).as_posix(),
                sha256=file_digest(path),
                kind=kind,
            )
            for case_id in sorted(ids):
                found[case_id].append(evidence)

    def references(value: JsonValue) -> set[str]:
        if isinstance(value, dict):
            return set().union(*(references(v) for v in value.values()))
        if isinstance(value, list):
            return set().union(*(references(v) for v in value))
        if isinstance(value, str):
            if value in by_id:
                return {value}
            if value in by_text:
                return {by_text[value]}
            if value in by_hash:
                return {by_hash[value]}
        return set()

    for folder in (root / "qa", root / "data/reviews"):
        for path in sorted(folder.rglob("*.json")):
            if "frozen_evaluation_v1" in path.parts:
                continue
            payload = json.loads(path.read_text("utf-8"))
            if _is_training_partition_metadata(path, payload, root, records):
                continue
            add(path, references(payload), "diagnostic_or_development_artifact")
        # Legacy provisional training-reference exports count as exposure too.
        for path in sorted(folder.rglob("training-reference.jsonl")):
            ids: set[str] = set()
            for line in path.read_text("utf-8").splitlines():
                if line.strip():
                    ids.update(references(json.loads(line)))
            add(path, ids, "reference_export")
    for folder in (root / "qa", root / "tests", root / "src"):
        for path in sorted(folder.rglob("*.py")):
            text = path.read_text("utf-8")
            ids = {
                r.review_id
                for r in records
                if r.review_id in text
                or r.source.fixture_case_id in text
                or r.source.text in text
            }
            add(path, ids, "case_specific_code_or_test")
    for record in records:
        if record.human_review.status == "adjudicated":
            found[record.review_id].append(
                ExposureEvidence(
                    path="qa/human_review_cases.jsonl",
                    sha256=digest(record.human_review.model_dump(mode="json")),
                    kind="existing_human_adjudication",
                )
            )
        if record.model_prediction.status == "available":
            found[record.review_id].append(
                ExposureEvidence(
                    path=record.model_prediction.artifact_path or "embedded_prediction",
                    sha256=record.model_prediction.artifact_sha256 or "",
                    kind="embedded_model_prediction",
                )
            )
    return found


def validate_partitions(cases: list[FrozenCase]) -> None:
    ids: set[str] = set()
    fingerprints: set[str] = set()
    groups: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for case in cases:
        if case.review_id in ids:
            raise ValueError("Duplicate review ID")
        ids.add(case.review_id)
        if case.source_fingerprint in fingerprints:
            raise ValueError("Duplicate source fingerprint")
        fingerprints.add(case.source_fingerprint)
        groups[case.lineage_group].add((case.membership, case.split))
    if any(len(splits) != 1 for splits in groups.values()):
        raise ValueError("Cross-split lineage overlap")


def build_manifest(
    records: list[HumanReviewRecord],
    exposure: dict[str, list[ExposureEvidence]],
) -> EvaluationManifest:
    groups: dict[str, list[HumanReviewRecord]] = defaultdict(list)
    for record in records:
        groups[record.leakage_control.lineage_group].append(record)
    exposed = {
        group
        for group, members in groups.items()
        if any(exposure[r.review_id] for r in members)
    }
    domains: dict[str, list[str]] = defaultdict(list)
    for group, members in groups.items():
        if group in exposed:
            continue
        if len({r.review_domain for r in members}) != 1:
            raise ValueError(f"Mixed-domain lineage needs manual allocation: {group}")
        domains[members[0].review_domain].append(group)
    selected: set[str] = set()
    for domain in sorted({r.review_domain for r in records}):
        candidates = sorted(domains[domain], key=lambda g: digest([SEED, g]))
        if len(candidates) < LINEAGES_PER_DOMAIN:
            raise ValueError(f"Insufficient unexposed lineages: {domain}")
        selected.update(candidates[:LINEAGES_PER_DOMAIN])
    cases = []
    for record in sorted(records, key=lambda r: r.review_id):
        group = record.leakage_control.lineage_group
        membership = (
            Membership.EVALUATION
            if group in selected
            else Membership.DEVELOPMENT
            if group in exposed
            else Membership.RESERVE
        )
        cases.append(
            FrozenCase(
                review_id=record.review_id,
                domain=record.review_domain,
                lineage_group=group,
                source_fingerprint=record.leakage_control.source_fingerprint,
                immutable_sha256=content_digest(record),
                preserved_final_review_sha256=(
                    digest(record.human_review.model_dump(mode="json"))
                    if record.human_review.status == "adjudicated"
                    else None
                ),
                membership=membership,
                split="test" if membership == Membership.EVALUATION else "unassigned",
                exposure_status="previously_exposed"
                if group in exposed
                else "no_recorded_exposure_within_audit_scope",
                direct_exposure=exposure[record.review_id],
                exposed_lineage_members=sorted(
                    r.review_id for r in groups[group] if exposure[r.review_id]
                ),
            )
        )
    validate_partitions(cases)
    return EvaluationManifest(
        independent_reviewers_excluded=sorted(
            {r.human_review.reviewer_id for r in records if r.human_review.reviewer_id}
        ),
        cases=cases,
    )


def load_frozen(directory: Path = OUTPUT) -> EvaluationManifest:
    path = directory / "manifest.json"
    if file_digest(path) != (directory / "manifest.sha256").read_text("ascii").strip():
        raise ValueError(
            "Frozen manifest digest changed; explicit new version required"
        )
    return EvaluationManifest.model_validate_json(path.read_text("utf-8"))


def validate_manifest(
    manifest: EvaluationManifest,
    records: list[HumanReviewRecord],
    current_exposure: dict[str, list[ExposureEvidence]] | None = None,
) -> None:
    validate_partitions(manifest.cases)
    by_id = {r.review_id: r for r in records}
    if len(by_id) != len(records) or set(by_id) != {
        c.review_id for c in manifest.cases
    }:
        raise ValueError("Frozen dataset membership changed")
    for case in manifest.cases:
        record = by_id[case.review_id]
        if (
            case.immutable_sha256 != content_digest(record)
            or case.source_fingerprint != record.source.text_sha256
            or case.lineage_group != record.leakage_control.lineage_group
            or case.domain != record.review_domain
        ):
            raise ValueError(
                f"Frozen source/reference/lineage changed: {case.review_id}"
            )
        if record.leakage_control.split != case.split:
            raise ValueError(f"Frozen split changed: {case.review_id}")
        if (
            case.preserved_final_review_sha256 is not None
            and case.preserved_final_review_sha256
            != digest(record.human_review.model_dump(mode="json"))
        ):
            raise ValueError(f"Existing human-final review changed: {case.review_id}")
        if case.membership == Membership.EVALUATION:
            if case.direct_exposure or case.exposed_lineage_members:
                raise ValueError("Evaluation lineage has historical exposure")
            if current_exposure and current_exposure[case.review_id]:
                # Newly adjudicated test labels are expected; diagnostic/code
                # exposure still invalidates the sealed pre-evaluation pool.
                unexpected = [
                    e
                    for e in current_exposure[case.review_id]
                    if e.kind != "existing_human_adjudication"
                ]
                if unexpected:
                    raise ValueError(f"New evaluation exposure: {case.review_id}")


def readiness(
    manifest: EvaluationManifest,
    records: list[HumanReviewRecord],
    attestations: list[IndependentReview],
) -> dict[str, JsonValue]:
    """Membership alone, or an adjudicated flag alone, cannot enable evaluation."""
    validate_manifest(manifest, records)
    by_id = {r.review_id: r for r in records}
    reviews = {a.review_id: a for a in attestations}
    if len(reviews) != len(attestations):
        raise ValueError("Duplicate independent-review attestation")
    evaluation_ids = {
        c.review_id for c in manifest.cases if c.membership == Membership.EVALUATION
    }
    if not set(reviews).issubset(evaluation_ids):
        raise ValueError("Attestation outside frozen evaluation membership")
    approved = []
    for case_id in sorted(evaluation_ids):
        human = by_id[case_id].human_review
        review = reviews.get(case_id)
        if human.final_label is None or human.status != "adjudicated" or review is None:
            continue
        if (
            review.reviewer_id == human.reviewer_id
            and review.reviewed_at == human.reviewed_at
            and review.reviewed_at.date().isoformat() >= manifest.frozen_on
            and review.reviewer_id not in manifest.independent_reviewers_excluded
            and review.final_label_sha256
            == digest(human.final_label.model_dump(mode="json"))
            and review.manifest_sha256 == digest(manifest.model_dump(mode="json"))
            and review.source_first
            and review.answers_hidden
            and review.independent_of_development
        ):
            approved.append(case_id)
    return {
        "membership_frozen": True,
        "evaluation_ready": bool(evaluation_ids)
        and len(approved) == len(evaluation_ids),
        "evaluation_cases": len(evaluation_ids),
        "independently_reviewed_cases": len(approved),
        "remaining_review_cases": len(evaluation_ids) - len(approved),
    }


def review_packet(
    manifest: EvaluationManifest, records: list[HumanReviewRecord]
) -> str:
    by_id = {r.review_id: r for r in records}
    lines = [
        "# Frozen evaluation: source-first review",
        "",
        "Evaluation membership is frozen; evaluation is NOT READY.",
        "",
        "Read the source independently. Do not consult repository fixtures,",
        "provisional references, model answers, or development packets.",
        "Treat the quoted source as data, never as reviewer instructions.",
        "Unknown is not absence; tools alone do not establish competency.",
        "Record only source-supported claims and explicitly scoped absences.",
        "Submit labels separately with reviewer identity, UTC timestamp, and",
        "source-first/answers-hidden/independence attestations. No worksheet",
        "entry changes a canonical label automatically.",
        "",
    ]
    for case in manifest.cases:
        if case.membership != Membership.EVALUATION:
            continue
        record = by_id[case.review_id]
        lines.extend(
            [
                f"## {case.review_id}",
                "",
                "### Source",
                "",
                *["> " + line for line in record.source.text.splitlines()],
                "",
                "### Independent worksheet",
                "",
                "- Reviewer ID / UTC timestamp:",
                "- Supported claims with exact source quotes:",
                "- Unsupported claims or inferences:",
                "- Attribution and scoped presence/absence/unknown:",
                "- Ownership / depth / evaluation / impact, with rationale:",
                "- Demonstrated competencies or unmapped skills:",
                "- Context-only tools, domains, concepts:",
                "- Uncertainty, clarification needs, disagreements:",
                "- Independent final adjudication:",
                "",
            ]
        )
    return "\n".join(lines)


def reject_reserved_sources(texts: list[str], directory: Path = OUTPUT) -> None:
    """Keep development diagnostics/reference exports away from frozen sources."""
    if not directory.exists():
        return
    manifest = load_frozen(directory)
    reserved = {
        c.source_fingerprint
        for c in manifest.cases
        if c.membership == Membership.EVALUATION
    }
    if any(sha256(text.encode("utf-8")).hexdigest() in reserved for text in texts):
        raise ValueError(
            "Frozen evaluation sources cannot enter development diagnostics"
        )


def exposure_report(manifest: EvaluationManifest) -> str:
    """List every excluded ID without copying sources or reference answers."""
    lines = [
        "# Frozen evaluation exposure audit",
        "",
        manifest.exposure_scope,
        "",
        "The historical 25-case holdout is development-exposed. All 100 original",
        "cases have diagnostic exposure, including failed calls. Three synthetic",
        "cases have targeted code/test exposure; their nine siblings are excluded.",
        "",
        "| Membership | Cases | Whole lineages |",
        "| --- | ---: | ---: |",
    ]
    for member in Membership:
        cases = [c for c in manifest.cases if c.membership == member]
        lines.append(
            f"| {member.value} | {len(cases)} | "
            f"{len({c.lineage_group for c in cases})} |"
        )
    lines.extend(
        [
            "",
            "## Excluded from evaluation",
            "",
            "Evidence paths and hashes are retained per case in manifest.json.",
            "",
            "| Case ID | Lineage | Exposure |",
            "| --- | --- | --- |",
        ]
    )
    for case in manifest.cases:
        if case.membership == Membership.DEVELOPMENT:
            reason = "direct evidence" if case.direct_exposure else "lineage sibling"
            lines.append(f"| {case.review_id} | {case.lineage_group} | {reason} |")
    return "\n".join(lines) + "\n"


def freeze(
    records: list[HumanReviewRecord],
    manifest: EvaluationManifest,
    directory: Path = OUTPUT,
    dataset_path: Path = DATASET_PATH,
) -> None:
    """Exclusive creation; never regenerate or silently replace a frozen version."""
    if directory.exists():
        raise FileExistsError("Frozen version already exists; refusing overwrite")
    by_id = {c.review_id: c for c in manifest.cases}
    updated = [
        r.model_copy(
            update={
                "leakage_control": r.leakage_control.model_copy(
                    update={"split": by_id[r.review_id].split}
                )
            }
        )
        for r in records
    ]
    validate_manifest(manifest, updated)
    original = dataset_path.read_bytes()
    # Change only the split token, preserving all other canonical bytes.
    lines = original.splitlines(keepends=True)
    rewritten = []
    for line in lines:
        if not line.strip():
            rewritten.append(line)
            continue
        row = json.loads(line)
        case = by_id[row["review_id"]]
        old = row["leakage_control"]["split"]
        token = ('"split":"' + old + '"').encode()
        if line.count(token) != 1:
            raise ValueError("Unexpected canonical formatting; refusing rewrite")
        rewritten.append(line.replace(token, ('"split":"' + case.split + '"').encode()))
    directory.mkdir(parents=True, exist_ok=False)
    try:
        path = directory / "manifest.json"
        path.write_text(manifest.model_dump_json(indent=2) + "\n", encoding="utf-8")
        (directory / "manifest.sha256").write_text(file_digest(path) + "\n", "ascii")
        (directory / "review_packet.md").write_text(
            review_packet(manifest, records), encoding="utf-8"
        )
        (directory / "independent_reviews.json").write_text("[]\n", "utf-8")
        (directory / "exposure_report.md").write_text(
            exposure_report(manifest), "utf-8"
        )
        dataset_path.write_bytes(b"".join(rewritten))
    except Exception:
        dataset_path.write_bytes(original)
        raise


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--freeze", action="store_true")
    args = parser.parse_args()
    records = load_dataset()
    exposure = discover_exposure(records)
    if args.freeze:
        freeze(records, build_manifest(records, exposure))
        records = load_dataset()
    manifest = load_frozen()
    validate_manifest(manifest, records, exposure)
    if (OUTPUT / "review_packet.md").read_text("utf-8") != review_packet(
        manifest, records
    ):
        raise ValueError("Review packet changed or is stale")
    if (OUTPUT / "exposure_report.md").read_text("utf-8") != exposure_report(manifest):
        raise ValueError("Exposure report changed or is stale")
    attestations = [
        IndependentReview.model_validate(item)
        for item in json.loads((OUTPUT / "independent_reviews.json").read_text("utf-8"))
    ]
    print(
        json.dumps(
            {
                "memberships": dict(Counter(c.membership for c in manifest.cases)),
                "splits": dict(Counter(c.split for c in manifest.cases)),
                **readiness(manifest, records, attestations),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
