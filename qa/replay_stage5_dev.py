"""Replay saved Stage 5 model calls through the current deterministic policies.

The original Qwen receipts are immutable inputs. This utility writes derived receipts
to a separate directory and never calls a model.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from qa.human_review_batch import BATCH_PATH, ReviewBatchManifest
from unihive.understanding import (
    SupportCheck,
    SupportReview,
    SupportVerdict,
    UnderstandingDraft,
    enforce_support_policies,
    load_evaluation_rubric,
    normalize_model_draft,
    supported_context_ids,
    supported_ids,
)

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "qa/human-review-qwen35-9b-stage4d-final3-20260930"


def _raw_text(receipt: dict[str, Any], name: str) -> str:
    matches = [call["text"] for call in receipt["raw_calls"] if call["name"] == name]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one saved {name} call")
    return str(matches[0])


def replay(receipt: dict[str, Any]) -> dict[str, Any]:
    draft = UnderstandingDraft.model_validate_json(
        _raw_text(receipt, "student_understanding"), strict=True
    )
    draft = normalize_model_draft(draft, load_evaluation_rubric())
    review = SupportReview.model_validate_json(
        _raw_text(receipt, "support_review"), strict=True
    )
    expected = {
        item.id
        for item in [
            *draft.claims,
            *draft.judgments,
            *draft.competencies,
            *draft.contexts,
        ]
    }
    retained_checks = [check for check in review.checks if check.target_id in expected]
    reviewed_ids = {check.target_id for check in retained_checks}
    retained_checks.extend(
        SupportCheck(
            target_id=target_id,
            verdict=SupportVerdict.UNCERTAIN,
            explanation=(
                "This target was added by current deterministic normalization after "
                "the saved SupportReview call; replay cannot infer a review verdict."
            ),
        )
        for target_id in sorted(expected - reviewed_ids)
    )
    review = review.model_copy(update={"checks": retained_checks})
    review = enforce_support_policies(draft, review)
    claims, judgments, competencies = supported_ids(draft, review)
    contexts = supported_context_ids(draft, review)

    derived = json.loads(json.dumps(receipt))
    model_output = derived["model_output"]
    model_output["draft"] = draft.model_dump(mode="json")
    model_output["support_review"] = review.model_dump(mode="json")
    model_output["supported_claim_ids"] = claims
    model_output["supported_judgment_ids"] = judgments
    model_output["supported_competency_ids"] = competencies
    model_output["supported_context_ids"] = contexts
    derived["replay"] = {
        "kind": "saved-output-deterministic-policy-replay",
        "model_called": False,
        "source_receipt_run": receipt["run_id"],
        "source_prompt_version": receipt["prompt_version"],
        "human_labels_used_by_pipeline": False,
    }
    return derived


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument(
        "--overlay",
        type=Path,
        action="append",
        default=[],
        help=(
            "Optional targeted-run directory. The last completed receipt for a "
            "case replaces the base receipt; failed attempts are retained elsewhere."
        ),
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists() and any(args.output.iterdir()):
        raise ValueError("Replay output directory must be new or empty")
    args.output.mkdir(parents=True, exist_ok=True)

    manifest = ReviewBatchManifest.model_validate_json(BATCH_PATH.read_text("utf-8"))
    completed = 0
    selected_sources: dict[str, int] = {}
    for selected in manifest.cases:
        source_path = args.input / f"{selected.review_id}.json"
        receipt = json.loads(source_path.read_text("utf-8"))
        for overlay in args.overlay:
            candidate_path = overlay / source_path.name
            if not candidate_path.exists():
                continue
            candidate = json.loads(candidate_path.read_text("utf-8"))
            if candidate["status"] == "completed":
                source_path = candidate_path
                receipt = candidate
        if receipt["status"] != "completed":
            raise ValueError(f"Cannot replay incomplete receipt: {selected.review_id}")
        derived = replay(receipt)
        relative_source = str(source_path.resolve().relative_to(ROOT)).replace(
            "\\", "/"
        )
        derived["replay"]["source_receipt"] = relative_source
        source_run = source_path.parent.name
        selected_sources[source_run] = selected_sources.get(source_run, 0) + 1
        (args.output / source_path.name).write_text(
            json.dumps(derived, indent=2, ensure_ascii=False) + "\n", "utf-8"
        )
        completed += 1

    summary = {
        "kind": "saved-output-deterministic-policy-replay",
        "model_called": False,
        "source_receipt_directory": str(args.input.relative_to(ROOT)).replace(
            "\\", "/"
        ),
        "cases_replayed": completed,
        "selected_source_runs": selected_sources,
        "human_labels_used_by_pipeline": False,
    }
    (args.output / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", "utf-8"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
