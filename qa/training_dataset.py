"""Stage 6 human-final-only SFT partition and export; never runs a model."""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from enum import StrEnum
from hashlib import sha256
from pathlib import Path

from pydantic import Field, JsonValue

from qa.evaluation_v2 import (  # type: ignore[attr-defined]
    EvaluationCase,
    normalized_text,
)
from qa.frozen_evaluation import (
    EvaluationManifest,
    Membership,
    digest,
    file_digest,
    load_frozen,
)
from qa.frozen_evaluation import (
    validate_manifest as validate_v1,
)
from qa.human_review_dataset import HumanReviewRecord, load_dataset, validate_label
from unihive.llm.understanding import PROMPTS, _citation_passages
from unihive.models import CoreModel
from unihive.taxonomy import load_taxonomy
from unihive.understanding import (
    SourceDocument,
    SupportReview,
    UnderstandingDraft,
    load_evaluation_rubric,
)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "qa/training_dataset_v1"
V2_CASES = ROOT / "qa/evaluation_v2/cases.jsonl"
SEED = "unihive-training-v1-2026-10-16"
SCHEMA = "training-partition-v1"


class Split(StrEnum):
    TRAIN = "train"
    VALIDATION = "validation"
    EXCLUDED_EVALUATION_V1 = "excluded_evaluation_v1"
    EXCLUDED_PENDING_LABEL = "excluded_pending_label"


class CaseEntry(CoreModel):
    review_id: str
    domain: str
    lineage_group: str
    source_fingerprint: str = Field(pattern=r"^[0-9a-f]{64}$")
    source_fixture: str
    v1_membership: Membership
    exposure_status: str
    canonical_split: str
    review_status: str
    reviewer_id: str | None
    final_label_sha256: str | None
    eligible: bool
    split: Split


class PartitionManifest(CoreModel):
    schema_version: str = SCHEMA
    selection_seed: str = SEED
    canonical_sha256: str
    v1_manifest_sha256: str
    v2_cases_sha256: str
    rubric_sha256: str
    taxonomy_sha256: str
    understanding_prompt_sha256: str
    support_review_prompt_sha256: str
    validation_target_cases: int = 6
    validation_lineages: list[str]
    cases: list[CaseEntry]


def _v2_cases(path: Path = V2_CASES) -> list[EvaluationCase]:
    return [
        EvaluationCase.model_validate_json(line)
        for line in path.read_text("utf-8").splitlines()
        if line.strip()
    ]


def build_manifest(
    records: list[HumanReviewRecord],
    v1: EvaluationManifest,
    *,
    v2_path: Path = V2_CASES,
) -> PartitionManifest:
    """Freeze a deterministic whole-lineage internal validation slice."""
    validate_v1(v1, records)
    v1_by_id = {case.review_id: case for case in v1.cases}
    v2 = _v2_cases(v2_path)
    v2_fingerprints = [doc.text_sha256 for case in v2 for doc in case.documents]
    if len(v2_fingerprints) != len(set(v2_fingerprints)):
        raise ValueError("Duplicate v2 source fingerprint")
    canonical_fingerprints = [r.source.text_sha256 for r in records]
    if len(canonical_fingerprints) != len(set(canonical_fingerprints)):
        raise ValueError("Duplicate canonical source fingerprint")
    if set(canonical_fingerprints) & set(v2_fingerprints):
        raise ValueError("Evaluation v2 source contaminates canonical data")
    canonical_normalized = {normalized_text(r.source.text) for r in records}
    canonical_lineages = {r.leakage_control.lineage_group for r in records}
    for case in v2:
        if case.provenance.lineage_key in canonical_lineages:
            raise ValueError("Evaluation v2 lineage contaminates canonical data")
        if any(
            normalized_text(doc.anonymized_text) in canonical_normalized
            for doc in case.documents
        ):
            raise ValueError(
                "Evaluation v2 normalized source duplicates canonical data"
            )

    eligible = [
        r
        for r in records
        if v1_by_id[r.review_id].membership != Membership.EVALUATION
        and r.human_review.status == "adjudicated"
        and r.human_review.final_label is not None
    ]
    groups: dict[str, list[HumanReviewRecord]] = defaultdict(list)
    for record in eligible:
        groups[record.leakage_control.lineage_group].append(record)
    ranked = sorted(
        groups,
        key=lambda group: sha256(f"{SEED}:{group}".encode()).hexdigest(),
    )
    validation_lineages: list[str] = []
    count = 0
    domain_total = Counter(record.review_domain for record in eligible)
    domain_selected: Counter[str] = Counter()
    for group in ranked:
        if count >= 6:
            break
        members = groups[group]
        group_domains = Counter(record.review_domain for record in members)
        if count + len(members) > 6 or any(
            domain_total[domain] - domain_selected[domain] - size < 1
            for domain, size in group_domains.items()
        ):
            continue
        validation_lineages.append(group)
        count += len(members)
        domain_selected.update(group_domains)
    if len(eligible) >= 6 and count != 6:
        raise ValueError(
            "Cannot form six-case lineage-safe domain-preserving validation"
        )
    entries: list[CaseEntry] = []
    for record in sorted(records, key=lambda item: item.review_id):
        frozen = v1_by_id[record.review_id]
        human = record.human_review
        approved = human.status == "adjudicated" and human.final_label is not None
        if frozen.membership == Membership.EVALUATION:
            split = Split.EXCLUDED_EVALUATION_V1
        elif not approved:
            split = Split.EXCLUDED_PENDING_LABEL
        elif record.leakage_control.lineage_group in validation_lineages:
            split = Split.VALIDATION
        else:
            split = Split.TRAIN
        entries.append(
            CaseEntry(
                review_id=record.review_id,
                domain=record.review_domain,
                lineage_group=record.leakage_control.lineage_group,
                source_fingerprint=record.source.text_sha256,
                source_fixture=(
                    f"{record.source.fixture_path}#{record.source.fixture_case_id}"
                ),
                v1_membership=frozen.membership,
                exposure_status=frozen.exposure_status,
                canonical_split=record.leakage_control.split,
                review_status=human.status,
                reviewer_id=human.reviewer_id,
                final_label_sha256=(
                    digest(human.final_label.model_dump(mode="json"))
                    if human.final_label is not None
                    else None
                ),
                eligible=split in (Split.TRAIN, Split.VALIDATION),
                split=split,
            )
        )
    manifest = PartitionManifest(
        canonical_sha256=file_digest(ROOT / "qa/human_review_cases.jsonl"),
        v1_manifest_sha256=file_digest(ROOT / "qa/frozen_evaluation_v1/manifest.json"),
        v2_cases_sha256=file_digest(v2_path),
        rubric_sha256=file_digest(ROOT / "data/taxonomy/evaluation_rubric.yaml"),
        taxonomy_sha256=file_digest(ROOT / "data/taxonomy/competencies.yaml"),
        understanding_prompt_sha256=file_digest(PROMPTS / "understanding_v1.txt"),
        support_review_prompt_sha256=file_digest(PROMPTS / "support_review_v1.txt"),
        validation_lineages=validation_lineages,
        cases=entries,
    )
    validate_partition(manifest)
    return manifest


def validate_partition(manifest: PartitionManifest) -> None:
    """Reject duplicate IDs, duplicate sources, lineage leakage and bad gates."""
    ids: set[str] = set()
    fingerprints: set[str] = set()
    lineage_splits: dict[str, set[Split]] = defaultdict(set)
    for case in manifest.cases:
        if case.review_id in ids:
            raise ValueError("Duplicate review ID")
        ids.add(case.review_id)
        if case.source_fingerprint in fingerprints:
            raise ValueError("Duplicate source fingerprint")
        fingerprints.add(case.source_fingerprint)
        if case.split in (Split.TRAIN, Split.VALIDATION):
            if not case.eligible or case.review_status != "adjudicated":
                raise ValueError("Missing or unapproved human-final label")
            if not case.reviewer_id or not case.final_label_sha256:
                raise ValueError("Missing human-final provenance")
            if case.v1_membership == Membership.EVALUATION:
                raise ValueError("Evaluation v1 contamination")
        elif case.eligible:
            raise ValueError("Excluded case marked eligible")
        if case.v1_membership == Membership.EVALUATION and (
            case.split != Split.EXCLUDED_EVALUATION_V1
        ):
            raise ValueError("Evaluation v1 contamination")
        lineage_splits[case.lineage_group].add(case.split)
    for splits in lineage_splits.values():
        if Split.TRAIN in splits and Split.VALIDATION in splits:
            raise ValueError("Cross-split source-lineage overlap")
        if Split.EXCLUDED_EVALUATION_V1 in splits and (
            Split.TRAIN in splits or Split.VALIDATION in splits
        ):
            raise ValueError("Evaluation lineage contamination")
    selected = {
        group
        for group, splits in lineage_splits.items()
        if Split.VALIDATION in splits
    }
    if selected != set(manifest.validation_lineages):
        raise ValueError("Validation lineage selection changed")


def validate_current(
    manifest: PartitionManifest,
    records: list[HumanReviewRecord],
    v1: EvaluationManifest,
    *,
    v2_path: Path = V2_CASES,
) -> None:
    validate_partition(manifest)
    if manifest != build_manifest(records, v1, v2_path=v2_path):
        raise ValueError("Training manifest differs from current source or labels")


def _example(
    record: HumanReviewRecord, task: str, instructions: str
) -> dict[str, JsonValue]:
    label = record.human_review.final_label
    if label is None:
        raise ValueError("Missing human-final label")
    document = SourceDocument(id=record.source.document_id, text=record.source.text)
    rubric = load_evaluation_rubric()
    taxonomy = load_taxonomy()
    catalog = {node.id: node.description for node in taxonomy.competencies}
    validate_label(label, record.source, taxonomy)
    if task == "understanding" and any(
        check.verdict != "supported" for check in label.support_review.checks
    ):
        raise ValueError(
            "Understanding target contains unsupported or uncertain claims"
        )
    payload: dict[str, object] = {
        "documents": [document.model_dump(mode="json")],
        "citation_passages": {document.id: _citation_passages(document)},
        "rubric": rubric.model_dump(mode="json"),
        "allowed_competencies": catalog,
    }
    if task == "understanding":
        target = label.understanding.model_dump(mode="json")
    elif task == "support_review":
        payload["draft"] = label.understanding.model_dump(mode="json")
        payload["required_review_target_ids"] = (
            [item.id for item in label.understanding.claims]
            + [item.id for item in label.understanding.judgments]
            + [item.id for item in label.understanding.competencies]
            + [item.id for item in label.understanding.contexts]
        )
        target = label.support_review.model_dump(mode="json")
    else:
        raise ValueError("Unknown SFT task")
    return {
        "messages": [
            {"role": "system", "content": instructions},
            {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
            {"role": "assistant", "content": json.dumps(target, ensure_ascii=False)},
        ]
    }


def export(
    manifest: PartitionManifest,
    records: list[HumanReviewRecord],
    v1: EvaluationManifest,
    *,
    directory: Path = OUTPUT,
    v2_path: Path = V2_CASES,
) -> dict[str, int]:
    """Write paired task examples and a separate provenance ledger, fail closed."""
    validate_current(manifest, records, v1, v2_path=v2_path)
    by_id = {record.review_id: record for record in records}
    outputs: dict[str, list[str]] = {}
    provenance: list[dict[str, JsonValue]] = []
    counts: dict[str, int] = {}
    task_counts: dict[str, int] = {}
    for split in (Split.TRAIN, Split.VALIDATION):
        selected = [case for case in manifest.cases if case.split == split]
        counts[split.value] = len(selected)
        for task in ("understanding", "support_review"):
            instructions = (PROMPTS / f"{task}_v1.txt").read_text("utf-8")
            rows: list[str] = []
            for case in selected:
                label = by_id[case.review_id].human_review.final_label
                if label is None:
                    raise ValueError("Missing human-final label")
                if task == "understanding" and any(
                    check.verdict != "supported"
                    for check in label.support_review.checks
                ):
                    # An adjudicated negative is input for SupportReview only.
                    continue
                example = _example(by_id[case.review_id], task, instructions)
                example_id = f"{task}:{case.review_id}"
                rows.append(json.dumps(example, ensure_ascii=False, sort_keys=True))
                provenance.append(
                    {
                        "example_id": example_id,
                        "task": task,
                        "split": split.value,
                        "review_id": case.review_id,
                        "lineage_group": case.lineage_group,
                        "source_fingerprint": case.source_fingerprint,
                        "final_label_sha256": case.final_label_sha256,
                        "reviewer_id": case.reviewer_id,
                        "example_sha256": digest(example),
                    }
                )
            outputs[f"{split.value}_{task}.jsonl"] = rows
            task_counts[f"{split.value}:{task}"] = len(rows)
    # Build and validate everything before writing any export file.
    if len({row["example_id"] for row in provenance}) != len(provenance):
        raise ValueError("Duplicate SFT example ID")
    if len({row["example_sha256"] for row in provenance}) != len(provenance):
        raise ValueError("Duplicate SFT example content")
    directory.mkdir(parents=True, exist_ok=True)
    for name, rows in outputs.items():
        (directory / name).write_text("\n".join(rows) + "\n", "utf-8")
    (directory / "provenance.jsonl").write_text(
        "\n".join(json.dumps(row, sort_keys=True) for row in provenance) + "\n",
        "utf-8",
    )
    names = [*outputs, "provenance.jsonl"]
    index = {
        "schema_version": "sft-export-index-v1",
        "partition_manifest_sha256": digest(manifest.model_dump(mode="json")),
        "counts": counts,
        "task_counts": task_counts,
        "files": {name: file_digest(directory / name) for name in names},
    }
    (directory / "export_index.json").write_text(
        json.dumps(index, indent=2, sort_keys=True) + "\n", "utf-8"
    )
    return counts


def validate_export_files(
    manifest: PartitionManifest, directory: Path = OUTPUT
) -> None:
    """Reject stale, edited, malformed or unattributed SFT output."""
    index = json.loads((directory / "export_index.json").read_text("utf-8"))
    if index["partition_manifest_sha256"] != digest(manifest.model_dump(mode="json")):
        raise ValueError("SFT export uses a different partition manifest")
    for name, expected in index["files"].items():
        if file_digest(directory / name) != expected:
            raise ValueError(f"SFT export file changed: {name}")
    provenance = [
        json.loads(line)
        for line in (directory / "provenance.jsonl").read_text("utf-8").splitlines()
        if line.strip()
    ]
    by_key = {(row["split"], row["task"], row["review_id"]): row for row in provenance}
    if len(by_key) != len(provenance):
        raise ValueError("Duplicate SFT provenance")
    manifest_by_id = {case.review_id: case for case in manifest.cases}
    seen: set[tuple[str, str, str]] = set()
    for split in (Split.TRAIN, Split.VALIDATION):
        for task in ("understanding", "support_review"):
            path = directory / f"{split.value}_{task}.jsonl"
            rows = [
                json.loads(line)
                for line in path.read_text("utf-8").splitlines()
                if line.strip()
            ]
            if len(rows) != index["task_counts"][f"{split.value}:{task}"]:
                raise ValueError("SFT split count mismatch")
            if task == "support_review" and len(rows) != index["counts"][split.value]:
                raise ValueError("SFT SupportReview coverage mismatch")
            matches = [
                row for row in provenance
                if row["split"] == split.value and row["task"] == task
            ]
            if len(matches) != len(rows):
                raise ValueError("SFT provenance count mismatch")
            for example, source in zip(rows, matches, strict=True):
                key = (split.value, task, source["review_id"])
                case = manifest_by_id.get(source["review_id"])
                if key in seen or case is None or case.split != split:
                    raise ValueError("SFT split or provenance contamination")
                seen.add(key)
                if (
                    source["example_sha256"] != digest(example)
                    or source["source_fingerprint"] != case.source_fingerprint
                    or source["final_label_sha256"] != case.final_label_sha256
                    or [message["role"] for message in example["messages"]]
                    != ["system", "user", "assistant"]
                ):
                    raise ValueError("SFT provenance mismatch")
                target = example["messages"][2]["content"]
                if task == "understanding":
                    UnderstandingDraft.model_validate_json(target, strict=True)
                else:
                    SupportReview.model_validate_json(target, strict=True)
    if len(seen) != len(provenance):
        raise ValueError("Unmatched SFT provenance")


def readiness(manifest: PartitionManifest) -> dict[str, JsonValue]:
    counts = Counter(case.split for case in manifest.cases)
    exposed_eligible = sum(
        case.eligible and case.v1_membership == Membership.DEVELOPMENT
        for case in manifest.cases
    )
    return {
        "human_final_eligible": counts[Split.TRAIN] + counts[Split.VALIDATION],
        "train": counts[Split.TRAIN],
        "validation": counts[Split.VALIDATION],
        "pending_label": counts[Split.EXCLUDED_PENDING_LABEL]
        + sum(
            case.review_status == "pending"
            for case in manifest.cases
            if case.split == Split.EXCLUDED_EVALUATION_V1
        ),
        "evaluation_v1_excluded": counts[Split.EXCLUDED_EVALUATION_V1],
        "development_exposed_eligible": exposed_eligible,
        "actual_training_ready": False,
        "blockers": [
            "Human-final corpus is small and entirely development-exposed/synthetic.",
            "Rubric is provisional and independent evaluation v2 has no cases.",
            "Validation is an internal development diagnostic, not a benchmark.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", action="store_true")
    parser.add_argument("--check-export", action="store_true")
    args = parser.parse_args()
    records = load_dataset()
    v1 = load_frozen()
    manifest = build_manifest(records, v1)
    path = OUTPUT / "manifest.json"
    if path.exists():
        saved = PartitionManifest.model_validate_json(path.read_text("utf-8"))
        validate_current(saved, records, v1)
        manifest = saved
    else:
        OUTPUT.mkdir(parents=True, exist_ok=True)
        path.write_text(manifest.model_dump_json(indent=2) + "\n", "utf-8")
    if args.export:
        export(manifest, records, v1)
    if args.check_export:
        validate_export_files(manifest)
    print(json.dumps(readiness(manifest), indent=2))


if __name__ == "__main__":
    main()
