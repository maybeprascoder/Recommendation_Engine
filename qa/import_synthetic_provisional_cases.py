"""Import exchange-format synthetic provisional cases into canonical review data."""

from __future__ import annotations

import argparse
import json
from hashlib import sha256
from pathlib import Path
from typing import Any

from qa.cross_domain_evidence import GoldenSuite
from qa.human_review_dataset import (
    DATASET_PATH,
    SCHEMA_VERSION,
    HumanReviewRecord,
    ModelPrediction,
    ReviewLabel,
    canonical_digest,
    clear_fixture_cache,
    digest_bytes,
    load_dataset,
    uncertainty_flags,
)

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = Path.home() / "Downloads/unihive_400_provisional_cases.jsonl"
FIXTURE_PATH = ROOT / "tests/fixtures/understanding/synthetic_provisional_v1.json"
REPORT_PATH = ROOT / "qa/human_review_synthetic_import_report.json"
FIXTURE_RELATIVE = "tests/fixtures/understanding/synthetic_provisional_v1.json"
EXPECTED_EXCHANGE_FORMAT = "unihive-synthetic-reference-v1"
DIMENSIONS = ("ownership", "depth", "evaluation", "impact")
CONTEXT_RATIONALE = (
    "Synthetic exchange context term; keep as provisional scenario context only. "
    "Do not treat this label as an independently extracted source fact unless "
    "a human reviewer verifies the exact source wording."
)

TOOL_CONTEXT_TERMS = {
    "ansys",
    "autocad",
    "bert",
    "c",
    "etabs",
    "java",
    "pandas",
    "python",
    "pytorch",
    "r",
    "scikit-learn",
    "solidworks",
    "sql",
    "wireshark",
}

OTHER_ATTRIBUTION_PATTERNS = (
    "my teammate",
    "my supervisor",
    "my colleague",
    "my lab partner",
    "the analyst",
    "the bioinformatician",
    "the clinic manager",
    "the first author",
    "the instructor",
    "the project engineer",
    "the researcher",
    "the simulation engineer",
)


def _hash_text(text: str) -> str:
    return sha256(text.encode("utf-8")).hexdigest()


def _load_existing_records_for_refresh() -> list[HumanReviewRecord]:
    try:
        return load_dataset()
    except ValueError as exc:
        if "Changed fixture" not in str(exc):
            raise
        return [
            HumanReviewRecord.model_validate(json.loads(line))
            for line in DATASET_PATH.read_text("utf-8").splitlines()
            if line.strip()
        ]


def _load_exchange(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line_number, line in enumerate(path.read_text("utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("exchange_format") != EXPECTED_EXCHANGE_FORMAT:
            raise ValueError(f"Unexpected exchange format on line {line_number}")
        if row.get("source_document", {}).get("text") != row.get("exact_source_text"):
            raise ValueError(f"Source document mismatch on line {line_number}")
        rows.append(row)
    if len(rows) != 400:
        raise ValueError(f"Expected 400 incoming rows, found {len(rows)}")
    return rows


def _detect_duplicates(
    incoming: list[dict[str, Any]], existing: list[HumanReviewRecord]
) -> dict[str, Any]:
    incoming_ids = [row["case_id"] for row in incoming]
    incoming_fingerprints = [_hash_text(row["exact_source_text"]) for row in incoming]
    existing_ids = [record.review_id for record in existing]
    existing_fingerprints = [record.source.text_sha256 for record in existing]
    duplicate_ids = sorted(
        {review_id for review_id in incoming_ids if incoming_ids.count(review_id) > 1}
    )
    duplicate_sources = sorted(
        {
            fingerprint
            for fingerprint in incoming_fingerprints
            if incoming_fingerprints.count(fingerprint) > 1
        }
    )
    id_collisions = sorted(set(incoming_ids).intersection(existing_ids))
    source_collisions = sorted(
        set(incoming_fingerprints).intersection(existing_fingerprints)
    )
    return {
        "incoming_id_duplicates": duplicate_ids,
        "incoming_source_duplicates": duplicate_sources,
        "id_collisions_with_existing": id_collisions,
        "source_collisions_with_existing": source_collisions,
    }


def _infer_attribution(row: dict[str, Any]) -> str:
    text = row["exact_source_text"].casefold()
    if row.get("attributed_context"):
        return "other"
    if any(pattern in text for pattern in OTHER_ATTRIBUTION_PATTERNS):
        return "other"
    return "student"


def _infer_category(row: dict[str, Any]) -> str:
    text = row["exact_source_text"].casefold()
    family = row["family_id"].casefold()
    domain = row["domain_category"]
    if domain == "research":
        publication_markers = (
            "preprint",
            "journal",
            "article",
            "citation",
            "peer-review",
            "peer_review",
        )
        has_publication_marker = any(
            marker in family or marker in text for marker in publication_markers
        )
        return "publication" if has_publication_marker else "research"
    if text.startswith("course topics") or "course" in text or "coursework" in text:
        return "coursework"
    if domain == "teaching":
        return "work"
    if domain == "semantic_traps":
        return "work"
    if "lab" in text or "preprint" in text:
        return "research"
    if (
        "team" in text
        or "supervisor" in text
        or "manager" in text
        or "service" in text
        or "api" in text
    ):
        return "work"
    return "project"


def _context_kind(label: str) -> str:
    return "tool" if label.casefold() in TOOL_CONTEXT_TERMS else "concept"


def _observed_skill(row: dict[str, Any], item: dict[str, Any]) -> str:
    if row["case_id"] == "hr-synthetic-v1-interdisciplinary-clinic-workflow-02":
        return "Mapped referral workflow and proposed a revised checklist"
    return str(item["observed_skill"])


def _provisional_interpretation(row: dict[str, Any]) -> str:
    if row["case_id"] == "hr-synthetic-v1-interdisciplinary-clinic-workflow-02":
        return (
            "Mapped referral workflow and proposed a revised checklist; "
            "systematic interview coding is not described."
        )
    return str(row["provisional_reference_interpretation"])


def _confirmed_absence(row: dict[str, Any]) -> list[str]:
    absences = []
    if row["presence_state"] == "reported_absent":
        absences.append(_provisional_interpretation(row))
    for scoped in row["scoped_presence_states"]:
        if scoped["state"] != "CONFIRMED_ABSENT":
            continue
        absences.append(
            f"{scoped['state']}: {scoped['scope']} "
            f"({scoped['basis']})"
        )
    return list(dict.fromkeys(absences))


def _citation(source_text: str) -> dict[str, str]:
    return {"document_id": "source", "quote": source_text}


def _target_ids(draft: dict[str, Any]) -> list[str]:
    return [
        item["id"]
        for group in ("claims", "judgments", "competencies", "contexts")
        for item in draft[group]
    ]


def _support_review(draft: dict[str, Any]) -> dict[str, Any]:
    checks = [
        {
            "target_id": target_id,
            "verdict": "supported",
            "explanation": "Provisional synthetic reference; pending human review.",
        }
        for target_id in _target_ids(draft)
    ]
    return {"checks": checks, "duplicate_groups": []}


def _understanding(row: dict[str, Any]) -> dict[str, Any]:
    source_text = row["exact_source_text"]
    cite = [_citation(source_text)]
    claim = {
        "id": "c1",
        "category": _infer_category(row),
        "statement": source_text,
        "attribution": _infer_attribution(row),
        "presence": row["presence_state"],
        "citations": cite,
        "duplicate_of": None,
    }
    rationale = " ".join(
        dict.fromkeys(
            item
            for item in (
                _provisional_interpretation(row),
                row.get("uncertainty_notes") or "",
            )
            if item
        )
    )
    judgments = [
        {
            "id": f"j1-{dimension}",
            "claim_id": "c1",
            "dimension": dimension,
            "label": row[dimension],
            "rationale": rationale,
            "citations": cite,
        }
        for dimension in DIMENSIONS
    ]
    competencies = [
        {
            "id": f"s{index}",
            "claim_id": "c1",
            "competency_id": item.get("taxonomy_id"),
            "observed_skill": _observed_skill(row, item),
            "rationale": rationale,
            "citations": cite,
        }
        for index, item in enumerate(row["expected_competency_evidence"], start=1)
    ]
    contexts = [
        {
            "id": f"t{index}",
            "claim_id": "c1",
            "kind": _context_kind(label),
            "label": label,
            "rationale": CONTEXT_RATIONALE,
            "citations": cite,
        }
        for index, label in enumerate(row["context_only_terms"], start=1)
    ]
    questions = [
        {
            "claim_id": "c1",
            "question": str(question),
            "reason": "Pending policy question from the synthetic exchange file.",
        }
        for question in row["policy_questions"]
    ]
    return {
        "claims": [claim],
        "academics": [],
        "judgments": judgments,
        "competencies": competencies,
        "contexts": contexts,
        "questions": questions,
        "unassessed": [],
    }


def _supported_ids(draft: dict[str, Any]) -> dict[str, list[str]]:
    claim = draft["claims"][0]
    claim_supported = ["c1"]
    applicant_credit = (
        claim["attribution"] == "student" and claim["presence"] == "reported_present"
    )
    return {
        "claims": claim_supported,
        "judgments": [
            item["id"]
            for item in draft["judgments"]
            if applicant_credit and item["label"] != "unknown"
        ],
        "competencies": [
            item["id"] for item in draft["competencies"] if applicant_credit
        ],
        "contexts": [item["id"] for item in draft["contexts"]],
    }


def _golden_case(row: dict[str, Any]) -> dict[str, Any]:
    draft = _understanding(row)
    supported = _supported_ids(draft)
    methods = [
        item["observed_skill"] for item in draft["competencies"]
    ]
    contexts = draft["contexts"]
    return {
        "id": row["case_id"],
        "domain": row["domain_category"],
        "strength": ",".join(row["risk_types"]) or "synthetic",
        "source_text": row["exact_source_text"],
        "semantic_context": {
            "domain_concepts": [
                item["label"] for item in contexts if item["kind"] != "tool"
            ],
            "recognized_tools": [
                item["label"] for item in contexts if item["kind"] == "tool"
            ],
            "methods_performed": methods,
            "note": row["why_useful"],
        },
        "expected_understanding": draft,
        "expected_support_review": _support_review(draft),
        "expected_supported_ids": supported,
        "unknown_fields": [
            dimension for dimension in DIMENSIONS if row[dimension] == "unknown"
        ],
        "coverage_gaps": [
            item["observed_skill"]
            for item in draft["competencies"]
            if item["competency_id"] is None
        ],
        "confirmed_absence": _confirmed_absence(row),
        "forbidden_inferences": row["unsupported_inferences"],
        "forbidden_competency_ids": [],
        "annotation_status": "ai_generated_provisional",
        "validated_by": None,
        "review_challenge": {
            "draft": draft,
            "expected_review": _support_review(draft),
            "rejected_ids": [],
        },
        "claim_expectations": [],
        "live_focus": False,
    }


def _fixture(rows: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "version": "synthetic-provisional-v1",
        "provisional": True,
        "validated_by": None,
        "source": None,
        "description": (
            "AI-generated provisional synthetic cases imported for human review; "
            "not human-adjudicated and not scoring targets."
        ),
        "cases": [_golden_case(row) for row in rows],
        "probes": [],
    }


def _record(
    row: dict[str, Any],
    fixture_sha256: str,
    fixture_cases: dict[str, dict[str, Any]],
) -> HumanReviewRecord:
    source_text = row["exact_source_text"]
    case_id = row["case_id"]
    label = ReviewLabel(
        understanding=fixture_cases[case_id]["expected_understanding"],
        support_review=fixture_cases[case_id]["expected_support_review"],
        demonstrated_methods=[
            item["observed_skill"]
            for item in fixture_cases[case_id]["expected_understanding"][
                "competencies"
            ]
        ],
    )
    flags = uncertainty_flags(label, "provisional_reference")
    return HumanReviewRecord(
        schema_version=SCHEMA_VERSION,
        review_id=case_id,
        review_domain=row["domain_category"],
        source={
            "fixture_path": FIXTURE_RELATIVE,
            "fixture_case_id": case_id,
            "document_id": "source",
            "text": source_text,
            "text_sha256": _hash_text(source_text),
            "fixture_sha256": fixture_sha256,
            "fixture_case_sha256": canonical_digest(fixture_cases[case_id]),
        },
        provisional_reference={
            "status": "provisional",
            "annotation_status": "ai_generated_provisional",
            "label": label.model_dump(mode="json"),
        },
        model_prediction=ModelPrediction(
            status="not_available",
            artifact_path=None,
            artifact_sha256=None,
            label_sha256=None,
            provider=None,
            model=None,
            prompt_version=None,
            label=None,
            unavailable_reason=(
                "Synthetic provisional import; no model run recorded. Qwen not run."
            ),
        ),
        human_review={
            "status": "pending",
            "reviewer_id": None,
            "reviewed_at": None,
            "final_label": None,
            "uncertain_fields": [item.model_dump(mode="json") for item in flags],
            "disputed_fields": [],
            "notes": [],
        },
        leakage_control={
            "lineage_group": row["family_id"],
            "source_fingerprint": _hash_text(source_text),
            "split": "unassigned",
        },
    )


def prepare_import(source: Path) -> tuple[dict[str, Any], list[HumanReviewRecord]]:
    incoming = _load_exchange(source)
    existing = load_dataset()
    duplicates = _detect_duplicates(incoming, existing)
    if any(duplicates.values()):
        raise ValueError(f"Duplicate or collision detected: {duplicates}")
    return _converted_records(incoming)


def _converted_records(
    incoming: list[dict[str, Any]]
) -> tuple[dict[str, Any], list[HumanReviewRecord]]:
    fixture = _fixture(incoming)
    GoldenSuite.model_validate(fixture)
    fixture_bytes = json.dumps(
        fixture, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    fixture_sha256 = digest_bytes(fixture_bytes)
    fixture_cases = {case["id"]: case for case in fixture["cases"]}
    records = [
        _record(row, fixture_sha256, fixture_cases)
        for row in incoming
    ]
    record_ids = [record.review_id for record in records]
    if len(record_ids) != len(set(record_ids)):
        raise ValueError("Converted record IDs are not unique")
    return fixture, records


def write_import(source: Path) -> dict[str, Any]:
    if (ROOT / "qa/frozen_evaluation_v1").exists():
        raise ValueError("Cannot refresh source/reference data in a frozen dataset")
    incoming = _load_exchange(source)
    existing = _load_existing_records_for_refresh()
    duplicates = _detect_duplicates(incoming, existing)
    incoming_ids = {row["case_id"] for row in incoming}
    existing_by_id = {record.review_id: record for record in existing}
    if set(duplicates["id_collisions_with_existing"]) == incoming_ids:
        mismatched = [
            row["case_id"]
            for row in incoming
            if existing_by_id[row["case_id"]].source.text_sha256
            != _hash_text(row["exact_source_text"])
        ]
        if mismatched:
            raise ValueError(
                f"Existing imported records have changed sources: {mismatched}"
            )
        fixture, refreshed_records = _converted_records(incoming)
        _write_fixture(fixture)
        refreshed_by_id = {
            record.review_id: record for record in refreshed_records
        }
        merged = [
            refreshed_by_id.get(record.review_id, record)
            for record in existing
        ]
        _write_dataset(merged)
        loaded = load_dataset()
        report = _import_report(
            source=source,
            loaded=loaded,
            imported_ids=incoming_ids,
            status="already_imported_refreshed",
        )
        REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True), "utf-8")
        return report

    fixture, records = prepare_import(source)
    _write_fixture(fixture)

    existing = load_dataset()
    _write_dataset([*existing, *records])

    loaded = load_dataset()
    synthetic_ids = {record.review_id for record in records}
    report = _import_report(
        source=source,
        loaded=loaded,
        imported_ids=synthetic_ids,
        status="passed",
    )
    REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True), "utf-8")
    return report


def _write_fixture(fixture: dict[str, Any]) -> None:
    fixture_text = json.dumps(
        fixture, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    )
    FIXTURE_PATH.write_text(fixture_text, "utf-8")
    clear_fixture_cache()


def _write_dataset(records: list[HumanReviewRecord]) -> None:
    text = "".join(
        json.dumps(
            record.model_dump(mode="json"),
            ensure_ascii=False,
            separators=(",", ":"),
        )
        + "\n"
        for record in records
    )
    DATASET_PATH.write_text(text, "utf-8")


def _import_report(
    *,
    source: Path,
    loaded: list[HumanReviewRecord],
    imported_ids: set[str],
    status: str,
) -> dict[str, Any]:
    return {
        "status": status,
        "source": str(source),
        "fixture_path": str(FIXTURE_PATH.relative_to(ROOT)),
        "dataset_path": str(DATASET_PATH.relative_to(ROOT)),
        "imported_records": len(imported_ids),
        "total_records": len(loaded),
        "synthetic_pending": sum(
            record.review_id in imported_ids
            and record.human_review.status == "pending"
            for record in loaded
        ),
        "synthetic_final_labels": sum(
            record.review_id in imported_ids
            and record.human_review.final_label is not None
            for record in loaded
        ),
        "model_predictions_available": sum(
            record.model_prediction.status == "available" for record in loaded
        ),
        "domains": {
            domain: sum(record.review_domain == domain for record in loaded)
            for domain in sorted({record.review_domain for record in loaded})
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    report = write_import(args.source) if args.write else {
        "status": "dry_run_passed",
        "records": len(prepare_import(args.source)[1]),
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
