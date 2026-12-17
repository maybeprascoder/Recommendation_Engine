"""Prepare and verify a source-first Stage 6 development review batch."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path
from typing import TypedDict

from qa.frozen_evaluation import Membership, file_digest, load_frozen
from qa.human_review_dataset import HumanReviewRecord, load_dataset

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "qa/stage6_review_batch_v1"
SEED = "unihive-stage6-review-batch-v1-2026-11-06"

# Chosen from source text and lineage metadata, without provisional/model answers.
SELECTION: dict[str, tuple[str, ...]] = {
    "civil": (
        "hr-civil-structural-design",
        "hr-stage4b-civil-drafting-guided",
        "hr-stage4b-civil-load-analysis",
        "hr-stage4b-civil-load-number-trap",
        "hr-stage4b-civil-retaining-wall",
        "hr-stage4b-civil-team-analysis",
    ),
    "computer_science": (
        "hr-computer-science-programming",
        "hr-stage4b-cs-architected-vague",
        "hr-stage4b-cs-assisted-bugfix",
        "hr-stage4b-cs-cloud-template",
        "hr-stage4b-cs-memory-investigation",
        "hr-stage4b-cs-shared-api",
    ),
    "cybersecurity": (
        "hr-cybersecurity-packet-analysis",
        "hr-stage4b-crypto-test-vectors",
        "hr-stage4b-cyber-kali-bare",
        "hr-stage4b-cyber-nessus-guided",
        "hr-stage4b-net-migration-led",
        "hr-stage4b-net-retransmission-debug",
    ),
    "electrical_embedded": (
        "hr-electrical-embedded-design",
        "hr-stage4b-ee-arduino-tutorial",
        "hr-stage4b-ee-control-adopted",
        "hr-stage4b-ee-matlab-circuit",
        "hr-stage4b-ee-sensor-calibration",
        "hr-stage4b-ee-team-pcb",
    ),
    "interdisciplinary": (
        "hr-stage4b-inter-digital-installation",
        "hr-stage4b-inter-drone-mixed",
        "hr-stage4b-inter-env-sensor",
        "hr-stage4b-inter-finance-workflow",
        "hr-stage4b-inter-missing-domain",
        "hr-synthetic-v1-interdisciplinary-clinic-workflow-02",
    ),
    "machine_learning": (
        "hr-stage4b-bio-ml-pipeline",
        "hr-stage4b-dashboard-reporting",
        "hr-stage4b-ml-improved-vague",
        "hr-stage4b-ml-team-component",
        "hr-stage4b-ml-tutorial-classifier",
        "hr-stage4b-nlp-error-analysis",
    ),
    "mechanical": (
        "hr-mechanical-simulation",
        "hr-stage4b-mech-alternatives",
        "hr-stage4b-mech-ansys-bare",
        "hr-stage4b-mech-assembly-fit",
        "hr-stage4b-mech-fabricated-not-designed",
        "hr-stage4b-mech-team-built",
    ),
    "research": (
        "hr-qualitative-research",
        "hr-stage4b-inter-policy-analysis",
        "hr-stage4b-research-interviews-only",
        "hr-stage4b-research-preprint-method",
        "hr-stage4b-research-team-mixed-method",
        "hr-synthetic-v1-research-peer-review-03",
    ),
    "semantic_traps": (
        "hr-stage4b-cyber-title-vague",
        "hr-stage4b-trap-comparison-impact",
        "hr-stage4b-trap-resume-silent",
        "hr-stage4b-trap-unmapped-drafting",
        "hr-synthetic-v1-semantic_traps-adoption-vs-proposal-03",
        "hr-synthetic-v1-semantic_traps-team-vs-self-03",
    ),
    "teaching": (
        "hr-stage4b-teach-mentor-vague",
        "hr-stage4b-teach-ta-title",
        "hr-stage4b-teach-tutoring",
        "hr-teaching-instruction",
        "hr-synthetic-v1-teaching-lesson-rubric-03",
        "hr-synthetic-v1-teaching-peer-feedback-02",
    ),
}


class SelectedCase(TypedDict):
    blind_id: str
    review_id: str
    domain: str
    lineage_group: str
    source_sha256: str
    frozen_membership: str


class ReviewBatch(TypedDict):
    schema_version: str
    selection_seed: str
    canonical_sha256: str
    frozen_manifest_sha256: str
    status: str
    cases: list[SelectedCase]


def build_batch(records: list[HumanReviewRecord]) -> ReviewBatch:
    """Gate selected IDs on canonical status and frozen lineage membership."""
    frozen = load_frozen()
    by_id = {record.review_id: record for record in records}
    by_frozen = {case.review_id: case for case in frozen.cases}
    evaluation_lineages = {
        case.lineage_group
        for case in frozen.cases
        if case.membership == Membership.EVALUATION
    }
    selected: list[SelectedCase] = []
    for domain, ids in sorted(SELECTION.items()):
        if len(ids) != 6:
            raise ValueError(f"Expected six selected cases in {domain}")
        for review_id in ids:
            record = by_id[review_id]
            case = by_frozen[review_id]
            if (
                record.review_domain != domain
                or record.human_review.status != "pending"
                or record.human_review.final_label is not None
                or case.membership == Membership.EVALUATION
                or case.lineage_group in evaluation_lineages
            ):
                raise ValueError(f"Ineligible review case: {review_id}")
            selected.append(
                {
                    "blind_id": "S6R-"
                    + sha256(f"{SEED}:{review_id}".encode()).hexdigest()[:10].upper(),
                    "review_id": review_id,
                    "domain": domain,
                    "lineage_group": case.lineage_group,
                    "source_sha256": record.source.text_sha256,
                    "frozen_membership": case.membership.value,
                }
            )
    selected_ids = [case["review_id"] for case in selected]
    aliases = [case["blind_id"] for case in selected]
    fingerprints = [case["source_sha256"] for case in selected]
    if len(selected_ids) != len(set(selected_ids)) or len(aliases) != len(set(aliases)):
        raise ValueError("Duplicate selected ID or blind ID")
    if len(fingerprints) != len(set(fingerprints)):
        raise ValueError("Duplicate selected source")
    return {
        "schema_version": "stage6-source-review-batch-v1",
        "selection_seed": SEED,
        "canonical_sha256": file_digest(ROOT / "qa/human_review_cases.jsonl"),
        "frozen_manifest_sha256": file_digest(
            ROOT / "qa/frozen_evaluation_v1/manifest.json"
        ),
        "status": "prepared_pending_rubric_approval",
        "cases": selected,
    }


def reviewer_packet(batch: ReviewBatch, records: list[HumanReviewRecord]) -> str:
    """Render sources without review IDs, provisional answers, or predictions."""
    by_id = {record.review_id: record for record in records}
    lines = [
        "# Stage 6 source-first review packet",
        "",
        "Prepared for development-data review; distribute only after rubric approval.",
        "Read the source before making any judgment. Quote exact source words.",
        "Unknown does not mean absent. Do not consult previous answers or "
        "model output.",
        "",
    ]
    for case in batch["cases"]:
        record = by_id[case["review_id"]]
        lines.extend(
            [
                f"## {case['blind_id']}",
                "",
                f"Source document: `{record.source.document_id}`",
                f"Source SHA-256: `{record.source.text_sha256}`",
                "",
                "### Source text",
                "",
                *[f"> {line}" for line in record.source.text.splitlines()],
                "",
                "Complete the matching blank worksheet independently.",
                "",
            ]
        )
    return "\n".join(lines)


def blank_worksheets(batch: ReviewBatch) -> str:
    """Create unfilled forms keyed only by blind ID."""
    rows: list[dict[str, object]] = []
    for case in batch["cases"]:
        rows.append(
            {
                "blind_id": case["blind_id"],
                "reviewer_id": "",
                "reviewed_at_utc": "",
                "source_first_attestation": None,
                "answers_hidden_attestation": None,
                "claims_with_exact_quotes": [],
                "attribution_and_presence": [],
                "ownership_depth_evaluation_impact_with_rationale": [],
                "demonstrated_competencies_or_unmapped_methods": [],
                "context_only_items": [],
                "unsupported_or_conflicting_claims": [],
                "uncertainty_and_questions": [],
                "independent_judgment": None,
            }
        )
    return "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows)


def artifacts() -> dict[str, str]:
    records = load_dataset()
    batch = build_batch(records)
    return {
        "selection.json": json.dumps(batch, indent=2) + "\n",
        "review_packet.md": reviewer_packet(batch, records),
        "blank_worksheets.jsonl": blank_worksheets(batch),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    expected = artifacts()
    if args.write:
        OUTPUT.mkdir(parents=True, exist_ok=False)
        for name, content in expected.items():
            (OUTPUT / name).write_text(content, "utf-8")
    else:
        for name, content in expected.items():
            if (OUTPUT / name).read_text("utf-8") != content:
                raise ValueError(f"Review batch artifact changed or stale: {name}")
    batch = json.loads(expected["selection.json"])
    print(
        json.dumps(
            {
                "selected": len(batch["cases"]),
                "domains": dict(Counter(c["domain"] for c in batch["cases"])),
                "lineages": len({c["lineage_group"] for c in batch["cases"]}),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
