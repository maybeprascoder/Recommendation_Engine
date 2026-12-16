"""Compare adjudicated Stage 5 labels with saved Stage 4D Qwen receipts."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from qa.human_review_batch import BATCH_PATH, ReviewBatchManifest
from qa.human_review_dataset import (
    DATASET_PATH,
    DisputedField,
    HumanReviewRecord,
    load_dataset,
    validate_record,
)
from unihive.taxonomy import load_taxonomy

ROOT = Path(__file__).resolve().parents[1]
RECEIPT_DIR = ROOT / "qa/human-review-qwen35-9b-stage4d-final3-20260930"


def _supported_ids(receipt: dict[str, Any]) -> set[str]:
    return {
        item["target_id"]
        for item in receipt["model_output"]["support_review"]["checks"]
        if item["verdict"] == "supported"
    }


def _competency_ids(items: list[dict[str, Any]]) -> set[str]:
    return {
        item["competency_id"] if item["competency_id"] is not None else "<null>"
        for item in items
    }


def compare(receipt_dir: Path = RECEIPT_DIR) -> dict[str, Any]:
    manifest = ReviewBatchManifest.model_validate_json(BATCH_PATH.read_text("utf-8"))
    selected = {item.review_id for item in manifest.cases}
    records = {
        record.review_id: record
        for record in load_dataset()
        if record.review_id in selected and record.human_review.status == "adjudicated"
    }
    comparisons: list[dict[str, Any]] = []
    for review_id, record in sorted(records.items()):
        path = receipt_dir / f"{review_id}.json"
        receipt = json.loads(path.read_text("utf-8"))
        if receipt["status"] != "completed":
            raise ValueError(f"Receipt is not completed: {review_id}")
        supported = _supported_ids(receipt)
        model_draft = receipt["model_output"]["draft"]
        model_claims = {
            item["id"]: item
            for item in model_draft["claims"]
            if item["id"] in supported
        }
        model_competencies = [
            item
            for item in model_draft["competencies"]
            if item["id"] in supported
            and item["claim_id"] in model_claims
            and model_claims[item["claim_id"]]["attribution"] == "student"
            and model_claims[item["claim_id"]]["presence"] == "reported_present"
        ]
        rejected_competencies = [
            {
                "competency_id": item["competency_id"],
                "observed_skill": item["observed_skill"],
            }
            for item in model_draft["competencies"]
            if item["id"] not in supported
        ]
        model_judgments = [
            item
            for item in model_draft["judgments"]
            if item["id"] in supported and item["claim_id"] in model_claims
        ]
        rejected_positive_judgments = [
            {"dimension": item["dimension"], "label": item["label"]}
            for item in model_draft["judgments"]
            if item["id"] not in supported and item["label"] != "unknown"
        ]

        final_label = record.human_review.final_label
        assert final_label is not None
        human_dump = final_label.understanding.model_dump(mode="json")
        human_competencies = human_dump["competencies"]
        human_ids = _competency_ids(human_competencies)
        model_ids = _competency_ids(model_competencies)

        def labels_by_dimension(items: list[dict[str, Any]]) -> dict[str, list[str]]:
            result: dict[str, set[str]] = {}
            for item in items:
                result.setdefault(item["dimension"], set()).add(item["label"])
            return {key: sorted(value) for key, value in sorted(result.items())}

        human_rubric = labels_by_dimension(human_dump["judgments"])
        model_rubric = labels_by_dimension(model_judgments)
        rubric_disagreements = {
            dimension: {
                "human": human_rubric.get(dimension, []),
                "qwen": model_rubric.get(dimension, []),
            }
            for dimension in sorted(set(human_rubric) | set(model_rubric))
            if human_rubric.get(dimension, []) != model_rubric.get(dimension, [])
        }
        human_claims = human_dump["claims"]
        claim_disagreement = {
            "human_attribution": sorted({item["attribution"] for item in human_claims}),
            "qwen_attribution": sorted(
                {item["attribution"] for item in model_claims.values()}
            ),
            "human_presence": sorted({item["presence"] for item in human_claims}),
            "qwen_presence": sorted(
                {item["presence"] for item in model_claims.values()}
            ),
        }
        if (
            claim_disagreement["human_attribution"]
            == claim_disagreement["qwen_attribution"]
            and claim_disagreement["human_presence"]
            == claim_disagreement["qwen_presence"]
        ):
            claim_disagreement = {}

        comparisons.append(
            {
                "review_id": review_id,
                "receipt": str(path.resolve().relative_to(ROOT)).replace("\\", "/"),
                "claim_disagreement": claim_disagreement,
                "unsupported_qwen_competencies_accepted": sorted(model_ids - human_ids),
                "human_competencies_missed": sorted(human_ids - model_ids),
                "qwen_competencies_supported": sorted(model_ids),
                "human_competencies": sorted(human_ids),
                "qwen_competencies_rejected_by_support_review": rejected_competencies,
                "qwen_positive_judgments_rejected_by_support_review": (
                    rejected_positive_judgments
                ),
                "rubric_disagreements": rubric_disagreements,
            }
        )

    summary = {
        "accepted_unsupported_competencies": sum(
            len(item["unsupported_qwen_competencies_accepted"]) for item in comparisons
        ),
        "cases_with_accepted_unsupported_competencies": sum(
            bool(item["unsupported_qwen_competencies_accepted"]) for item in comparisons
        ),
        "missed_human_competencies": sum(
            len(item["human_competencies_missed"]) for item in comparisons
        ),
        "cases_with_missed_human_competencies": sum(
            bool(item["human_competencies_missed"]) for item in comparisons
        ),
        "competency_proposals_rejected_by_support_review": sum(
            len(item["qwen_competencies_rejected_by_support_review"])
            for item in comparisons
        ),
        "cases_with_rubric_disagreements": sum(
            bool(item["rubric_disagreements"]) for item in comparisons
        ),
        "rubric_disagreement_dimensions": sum(
            len(item["rubric_disagreements"]) for item in comparisons
        ),
        "cases_with_claim_attribution_or_presence_disagreements": sum(
            bool(item["claim_disagreement"]) for item in comparisons
        ),
    }
    return {
        "receipt_run": receipt_dir.name,
        "adjudicated_cases_compared": len(comparisons),
        "completed_receipts": sum(
            (receipt_dir / f"{review_id}.json").exists() for review_id in records
        ),
        "summary": summary,
        "cases": comparisons,
    }


def _provisional_values(record: HumanReviewRecord) -> dict[str, Any]:
    understanding = record.provisional_reference.label.understanding
    return {
        "attribution": sorted(
            {item.attribution.value for item in understanding.claims}
        ),
        "presence": sorted({item.presence.value for item in understanding.claims}),
        "competencies": sorted(
            {
                item.competency_id if item.competency_id is not None else "<null>"
                for item in understanding.competencies
            }
        ),
        "rubric": {
            dimension: sorted(
                {
                    item.label
                    for item in understanding.judgments
                    if item.dimension == dimension
                }
            )
            for dimension in ("ownership", "depth", "evaluation", "impact")
        },
    }


def write_resolved_disputes(report: dict[str, Any]) -> None:
    comparison_by_id = {item["review_id"]: item for item in report["cases"]}
    records = load_dataset()
    updated: list[HumanReviewRecord] = []
    for record in records:
        comparison = comparison_by_id.get(record.review_id)
        if comparison is None:
            updated.append(record)
            continue
        provisional = _provisional_values(record)
        disputes: list[DisputedField] = []
        claim_disagreement = comparison["claim_disagreement"]
        for field in ("attribution", "presence"):
            if claim_disagreement:
                human_value = claim_disagreement[f"human_{field}"]
                model_value = claim_disagreement[f"qwen_{field}"]
                if human_value != model_value:
                    disputes.append(
                        DisputedField(
                            field_path=(
                                "human_review.final_label.understanding.claims"
                                f"[*].{field}"
                            ),
                            provisional_value=provisional[field],
                            model_value=model_value,
                            human_final_value=human_value,
                            resolution="resolved",
                            note=(
                                "Resolved by the named human review; the saved Qwen "
                                "receipt and provisional reference remain unchanged."
                            ),
                        )
                    )
        human_competencies = comparison["human_competencies"]
        model_competencies = comparison["qwen_competencies_supported"]
        if human_competencies != model_competencies:
            disputes.append(
                DisputedField(
                    field_path=(
                        "human_review.final_label.understanding.competencies"
                        "[*].competency_id"
                    ),
                    provisional_value=provisional["competencies"],
                    model_value=model_competencies,
                    human_final_value=human_competencies,
                    resolution="resolved",
                    note=(
                        "Resolved by the named human review; unsupported or missed "
                        "Qwen competency routing was not copied into the final label."
                    ),
                )
            )
        for dimension, values in comparison["rubric_disagreements"].items():
            disputes.append(
                DisputedField(
                    field_path=(
                        "human_review.final_label.understanding.judgments"
                        f"[*:{dimension}].label"
                    ),
                    provisional_value=provisional["rubric"][dimension],
                    model_value=values["qwen"],
                    human_final_value=values["human"],
                    resolution="resolved",
                    note=(
                        "Resolved by the named human review from source-first "
                        "adjudication."
                    ),
                )
            )
        updated.append(
            record.model_copy(
                update={
                    "human_review": record.human_review.model_copy(
                        update={"disputed_fields": disputes}
                    )
                }
            )
        )
    taxonomy = load_taxonomy()
    for record in updated:
        validate_record(record, taxonomy)
    DATASET_PATH.write_text(
        "".join(
            json.dumps(
                record.model_dump(mode="json"),
                ensure_ascii=False,
                separators=(",", ":"),
            )
            + "\n"
            for record in updated
        ),
        "utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--receipt-dir",
        type=Path,
        default=RECEIPT_DIR,
        help="Directory containing one saved receipt per review ID.",
    )
    parser.add_argument(
        "--write-disputes",
        action="store_true",
        help="Record resolved model/human disagreements in human_review only.",
    )
    parser.add_argument(
        "--summary-only",
        action="store_true",
        help="Print aggregate comparison counts without per-case detail.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Optionally save the comparison JSON instead of printing it.",
    )
    args = parser.parse_args()
    report = compare(args.receipt_dir)
    if args.write_disputes:
        write_resolved_disputes(report)
    output = (
        {
            "receipt_run": report["receipt_run"],
            "adjudicated_cases_compared": report["adjudicated_cases_compared"],
            "completed_receipts": report["completed_receipts"],
            "summary": report["summary"],
        }
        if args.summary_only
        else report
    )
    rendered = json.dumps(output, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.write_text(rendered, "utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
