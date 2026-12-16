"""Prepare source-first Stage 5 human-adjudication review materials."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from qa.human_review_batch import (
    BATCH_PATH,
    ReviewBatchCase,
    ReviewBatchManifest,
    load_review_batch,
)
from qa.human_review_dataset import DATASET_PATH, HumanReviewRecord, load_dataset

ROOT = Path(__file__).resolve().parents[1]
PACKET_PATH = ROOT / "qa/HUMAN_REVIEW_STAGE5_PACKET.md"
FORMS_PATH = ROOT / "qa/human_review_stage5_forms.jsonl"
GUIDE_PATH = ROOT / "qa/HUMAN_REVIEW_STAGE5.md"
SCHEMA_VERSION = "human-review-stage5-form-v1"

STAGE4D_SEMANTIC_EDGE_CASES: tuple[str, ...] = (
    "hr-stage4b-teach-ta-title",
    "hr-stage4b-trap-action-verb",
    "hr-stage4b-trap-third-party",
    "hr-stage4b-research-preprint-method",
    "hr-stage4b-teach-grading-only",
    "hr-stage4b-research-peer-reviewed-explicit",
    "hr-machine-learning-evaluation",
)

HIGH_PRIORITY_FOCUS_TERMS = {
    "bare_tool_context",
    "context_only",
    "explicit_absence",
    "measured_impact",
    "ownership_attribution",
    "publication_claim",
    "quantitative_analysis_boundary",
    "third_party_claim",
    "unknown_vs_absent",
    "unsupported_competency_routing",
}


def _stage4d_priority_index(review_id: str) -> int | None:
    try:
        return STAGE4D_SEMANTIC_EDGE_CASES.index(review_id)
    except ValueError:
        return None


def ordered_cases(manifest: ReviewBatchManifest) -> list[ReviewBatchCase]:
    """Put known Stage 4D semantic edge cases before the rest of the batch."""

    def sort_key(item: ReviewBatchCase) -> tuple[int, int, str, str]:
        stage4d_index = _stage4d_priority_index(item.review_id)
        if stage4d_index is not None:
            return (0, stage4d_index, item.review_domain, item.review_id)
        focus_priority = (
            0 if HIGH_PRIORITY_FOCUS_TERMS.intersection(item.review_focus) else 1
        )
        return (1, focus_priority, item.review_domain, item.review_id)

    return sorted(manifest.cases, key=sort_key)


def _json_block(value: Any) -> str:
    return json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False)


def _supported_ids(record: HumanReviewRecord) -> dict[str, list[str]]:
    if record.model_prediction.label is None:
        return {"claims": [], "judgments": [], "competencies": [], "contexts": []}
    checks = record.model_prediction.label.support_review.checks
    supported = {
        check.target_id for check in checks if check.verdict.value == "supported"
    }
    understanding = record.model_prediction.label.understanding
    return {
        "claims": [item.id for item in understanding.claims if item.id in supported],
        "judgments": [
            item.id for item in understanding.judgments if item.id in supported
        ],
        "competencies": [
            item.id for item in understanding.competencies if item.id in supported
        ],
        "contexts": [
            item.id for item in understanding.contexts if item.id in supported
        ],
    }


def blank_form(
    manifest: ReviewBatchManifest,
    case: ReviewBatchCase,
    record: HumanReviewRecord,
) -> dict[str, Any]:
    final_label = record.human_review.final_label
    if final_label is None:
        adjudication = {
            "supported_claims": [],
            "unsupported_claims": [],
            "presence_decisions": [
                {
                    "claim_summary": "",
                    "presence": "UNKNOWN",
                    "allowed_presence_values": [
                        "REPORTED_PRESENT",
                        "CONFIRMED_ABSENT",
                        "UNKNOWN",
                    ],
                    "source_quote": "",
                    "notes": "",
                }
            ],
            "ownership": [],
            "depth": [],
            "evaluation": [],
            "impact": [],
            "supported_competencies": [],
            "disagreements_or_uncertainty": [],
            "reviewer_notes": [],
            "final_adjudicated_label": None,
        }
    else:
        understanding = final_label.understanding
        presence_names = {
            "reported_present": "REPORTED_PRESENT",
            "reported_absent": "CONFIRMED_ABSENT",
            "unknown": "UNKNOWN",
        }
        unsupported_prefix = "Human-approved unsupported claims or inferences: "
        adjudication = {
            "supported_claims": [item.statement for item in understanding.claims],
            "unsupported_claims": [
                note.removeprefix(unsupported_prefix)
                for note in record.human_review.notes
                if note.startswith(unsupported_prefix)
            ],
            "presence_decisions": [
                {
                    "claim_summary": item.statement,
                    "presence": presence_names[item.presence.value],
                    "allowed_presence_values": [
                        "REPORTED_PRESENT",
                        "CONFIRMED_ABSENT",
                        "UNKNOWN",
                    ],
                    "source_quote": item.citations[0].quote,
                    "notes": "",
                }
                for item in understanding.claims
            ],
            "ownership": [
                {"claim_id": item.claim_id, "label": item.label}
                for item in understanding.judgments
                if item.dimension == "ownership"
            ],
            "depth": [
                {"claim_id": item.claim_id, "label": item.label}
                for item in understanding.judgments
                if item.dimension == "depth"
            ],
            "evaluation": [
                {"claim_id": item.claim_id, "label": item.label}
                for item in understanding.judgments
                if item.dimension == "evaluation"
            ],
            "impact": [
                {"claim_id": item.claim_id, "label": item.label}
                for item in understanding.judgments
                if item.dimension == "impact"
            ],
            "supported_competencies": [
                {
                    "claim_id": item.claim_id,
                    "competency_id": item.competency_id,
                    "observed_skill": item.observed_skill,
                }
                for item in understanding.competencies
            ],
            "disagreements_or_uncertainty": [
                item.reason for item in record.human_review.uncertain_fields
            ]
            + [item.note for item in record.human_review.disputed_fields],
            "reviewer_notes": record.human_review.notes,
            "final_adjudicated_label": final_label.model_dump(mode="json"),
        }
    return {
        "schema_version": SCHEMA_VERSION,
        "batch_id": manifest.batch_id,
        "review_id": record.review_id,
        "review_domain": record.review_domain,
        "review_focus": case.review_focus,
        "source": {
            "document_id": record.source.document_id,
            "text_sha256": record.source.text_sha256,
            "fixture_path": record.source.fixture_path,
            "fixture_case_id": record.source.fixture_case_id,
        },
        "review_state": {
            "status": record.human_review.status,
            "reviewer_id": record.human_review.reviewer_id,
            "reviewed_at": (
                record.human_review.reviewed_at.isoformat()
                if record.human_review.reviewed_at is not None
                else None
            ),
            "final_label_is_prefilled": False,
        },
        "source_first_adjudication": adjudication,
        "comparison_material_available_after_source_review": {
            "provisional_reference_status": record.provisional_reference.status,
            "model_prediction_status": record.model_prediction.status,
            "model_artifact_path": record.model_prediction.artifact_path,
        },
    }


def _format_blank_worksheet(form: dict[str, Any]) -> str:
    worksheet = form["source_first_adjudication"]
    return "\n".join(
        [
            "Fill this section before reading provisional/model interpretation.",
            "",
            "```json",
            _json_block(worksheet),
            "```",
        ]
    )


def _format_interpretation(label: Any) -> str:
    if label is None:
        return "Not available for this case."
    payload = label.model_dump(mode="json")
    return "\n".join(["```json", _json_block(payload), "```"])


def _format_model_summary(record: HumanReviewRecord) -> str:
    if record.model_prediction.label is None:
        return "Model prediction is not available for this case."
    payload = {
        "provider": record.model_prediction.provider,
        "model": record.model_prediction.model,
        "prompt_version": record.model_prediction.prompt_version,
        "artifact_path": record.model_prediction.artifact_path,
        "supported_ids_snapshot": _supported_ids(record),
    }
    return "\n".join(["```json", _json_block(payload), "```"])


def render_packet(
    manifest: ReviewBatchManifest,
    records_by_id: dict[str, HumanReviewRecord],
) -> str:
    ordered = ordered_cases(manifest)
    selected_ids = {case.review_id for case in manifest.cases}
    missing_edge_cases = [
        review_id
        for review_id in STAGE4D_SEMANTIC_EDGE_CASES
        if review_id not in selected_ids
    ]
    lines = [
        "# Stage 5 source-first human-review packet",
        "",
        "This packet is derived from `qa/human_review_batch_stage4c.json` and "
        "`qa/human_review_cases.jsonl`. It does not write gold labels, does not "
        "pre-fill `human_review.final_label`, and does not convert provisional "
        "references or model output into final review decisions.",
        "",
        "Review order puts Stage 4D semantic edge cases first when they are in "
        "the selected batch, followed by other high-risk boundary cases.",
        "",
        "Manual order:",
    ]
    for index, case in enumerate(ordered, start=1):
        stage4d_index = _stage4d_priority_index(case.review_id)
        marker = (
            "Stage 4D semantic edge"
            if stage4d_index is not None
            else "selected boundary case"
        )
        lines.append(
            f"{index}. `{case.review_id}` ({case.review_domain}) - {marker}; "
            f"focus: {', '.join(case.review_focus)}"
        )
    if missing_edge_cases:
        lines.extend(
            [
                "",
                "Stage 4D semantic edge cases not present in this already selected "
                "30-case batch: "
                + ", ".join(f"`{review_id}`" for review_id in missing_edge_cases)
                + ". Keep them in mind for a follow-up batch if needed.",
            ]
        )
    for index, case in enumerate(ordered, start=1):
        record = records_by_id[case.review_id]
        form = blank_form(manifest, case, record)
        lines.extend(
            [
                "",
                "---",
                "",
                f"## {index}. {record.review_id}",
                "",
                f"- Domain: `{record.review_domain}`",
                f"- Lineage group: `{record.leakage_control.lineage_group}`",
                f"- Review focus: {', '.join(case.review_focus)}",
                f"- Current human-review status: `{record.human_review.status}`",
                "",
                "### Source text - read first",
                "",
                "> " + record.source.text.replace("\n", "\n> "),
                "",
                "### Independent adjudication worksheet",
                "",
                _format_blank_worksheet(form),
                "",
                "### Provisional reference - comparison only",
                "",
                _format_interpretation(record.provisional_reference.label),
                "",
                "### Model interpretation - comparison only",
                "",
                _format_model_summary(record),
                "",
                _format_interpretation(record.model_prediction.label),
            ]
        )
    return "\n".join(lines).rstrip() + "\n"


def render_forms_jsonl(
    manifest: ReviewBatchManifest,
    records_by_id: dict[str, HumanReviewRecord],
) -> str:
    return "".join(
        json.dumps(
            blank_form(manifest, case, records_by_id[case.review_id]),
            sort_keys=True,
            separators=(",", ":"),
        )
        + "\n"
        for case in ordered_cases(manifest)
    )


def prepare_stage5_materials(
    *,
    packet_path: Path = PACKET_PATH,
    forms_path: Path = FORMS_PATH,
    manifest_path: Path = BATCH_PATH,
    dataset_path: Path = DATASET_PATH,
    write: bool = True,
) -> tuple[str, str]:
    manifest = load_review_batch(manifest_path, dataset_path)
    records_by_id = {record.review_id: record for record in load_dataset(dataset_path)}
    packet = render_packet(manifest, records_by_id)
    forms = render_forms_jsonl(manifest, records_by_id)
    if write:
        packet_path.write_text(packet, "utf-8")
        forms_path.write_text(forms, "utf-8")
    return packet, forms


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate that checked-in Stage 5 materials are current.",
    )
    args = parser.parse_args()
    packet, forms = prepare_stage5_materials(write=not args.check)
    if args.check:
        expected = {
            PACKET_PATH: packet,
            FORMS_PATH: forms,
        }
        for path, content in expected.items():
            if path.read_text("utf-8") != content:
                raise SystemExit(f"Stage 5 material is stale: {path}")
    print(
        json.dumps(
            {
                "forms_path": str(FORMS_PATH.relative_to(ROOT)),
                "packet_path": str(PACKET_PATH.relative_to(ROOT)),
                "status": "current",
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
