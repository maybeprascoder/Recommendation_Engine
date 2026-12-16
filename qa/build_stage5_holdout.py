"""Historical Stage 5 selection, now classified as development-exposed.

Retained for provenance and regression tests. This is NOT the frozen evaluation
manifest; use qa.frozen_evaluation for current membership and readiness.
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from qa.human_review_batch import (
    BATCH_PATH,
    ReviewBatchCase,
    ReviewBatchManifest,
    immutable_record_digest,
    load_review_batch,
    validate_review_batch,
)
from qa.human_review_dataset import DATASET_PATH, HumanReviewRecord, load_dataset

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "qa/stage5_independent_evaluation_holdout.json"
CANONICAL_FIXTURE = "tests/fixtures/understanding/human_review_stage4b.json"
HOLDOUT_SIZE = 25


def select_holdout(records: list[HumanReviewRecord]) -> list[HumanReviewRecord]:
    development = load_review_batch(BATCH_PATH, DATASET_PATH)
    development_ids = {case.review_id for case in development.cases}
    development_lineages = {case.lineage_group for case in development.cases}
    by_domain: dict[str, list[HumanReviewRecord]] = defaultdict(list)
    for record in records:
        if (
            record.review_id not in development_ids
            and record.source.fixture_path == CANONICAL_FIXTURE
            and record.human_review.status == "pending"
            and record.human_review.final_label is None
        ):
            by_domain[record.review_domain].append(record)
    for candidates in by_domain.values():
        candidates.sort(
            key=lambda item: (
                item.leakage_control.lineage_group in development_lineages,
                item.review_id,
            )
        )

    selected: list[HumanReviewRecord] = []
    domains = sorted(by_domain)
    while len(selected) < HOLDOUT_SIZE:
        progressed = False
        for domain in domains:
            if by_domain[domain] and len(selected) < HOLDOUT_SIZE:
                selected.append(by_domain[domain].pop(0))
                progressed = True
        if not progressed:
            raise ValueError("Not enough pending canonical cases for the holdout")
    return selected


def build_manifest(records: list[HumanReviewRecord]) -> ReviewBatchManifest:
    return ReviewBatchManifest(
        schema_version="human-review-batch-v1",
        batch_id="stage5-independent-evaluation-holdout-v1",
        dataset_path="qa/human_review_cases.jsonl",
        cases=[
            ReviewBatchCase(
                review_id=record.review_id,
                review_domain=record.review_domain,
                lineage_group=record.leakage_control.lineage_group,
                source_fingerprint=record.leakage_control.source_fingerprint,
                immutable_record_sha256=immutable_record_digest(record),
                review_focus=[
                    "future_independent_evaluation",
                    "human_review_pending",
                ],
            )
            for record in select_holdout(records)
        ],
    )


def main() -> None:
    if (ROOT / "qa/frozen_evaluation_v1").exists():
        raise ValueError("Legacy holdout is exposed; use qa.frozen_evaluation")
    records = load_dataset()
    manifest = build_manifest(records)
    validate_review_batch(manifest, records)
    OUTPUT.write_text(
        json.dumps(manifest.model_dump(mode="json"), indent=2, ensure_ascii=False)
        + "\n",
        "utf-8",
    )
    print(json.dumps({"output": str(OUTPUT.relative_to(ROOT)), "cases": HOLDOUT_SIZE}))


if __name__ == "__main__":
    main()
