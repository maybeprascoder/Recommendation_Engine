"""Imported synthetic provisional cases stay pending and non-model-generated."""

import json
from pathlib import Path

from qa.human_review_dataset import load_dataset

ROOT = Path(__file__).resolve().parents[1]


def test_synthetic_provisional_import_is_pending_and_unlabeled():
    records = [
        record
        for record in load_dataset()
        if record.review_id.startswith("hr-synthetic-v1-")
    ]

    assert len(records) == 400
    assert all(record.human_review.status == "pending" for record in records)
    assert all(record.human_review.final_label is None for record in records)
    assert all(record.model_prediction.status == "not_available" for record in records)
    assert sum(record.leakage_control.split == "test" for record in records) == 80
    assert sum(
        record.leakage_control.split == "unassigned" for record in records
    ) == 320
    assert {
        record.source.fixture_path for record in records
    } == {"tests/fixtures/understanding/synthetic_provisional_v1.json"}


def test_synthetic_provisional_import_has_no_duplicate_ids_or_sources():
    records = [
        record
        for record in load_dataset()
        if record.review_id.startswith("hr-synthetic-v1-")
    ]
    ids = [record.review_id for record in records]
    fingerprints = [record.source.text_sha256 for record in records]

    assert len(ids) == len(set(ids))
    assert len(fingerprints) == len(set(fingerprints))


def test_synthetic_context_terms_are_scenario_context_only():
    records = [
        record
        for record in load_dataset()
        if record.review_id.startswith("hr-synthetic-v1-")
    ]
    contexts = [
        context
        for record in records
        for context in record.provisional_reference.label.understanding.contexts
    ]

    assert contexts
    assert all(
        context.rationale
        == (
            "Synthetic exchange context term; keep as provisional scenario context "
            "only. Do not treat this label as an independently extracted source "
            "fact unless a human reviewer verifies the exact source wording."
        )
        for context in contexts
    )


def test_clinic_workflow_label_says_student_proposed_checklist():
    record = next(
        record
        for record in load_dataset()
        if record.review_id == "hr-synthetic-v1-interdisciplinary-clinic-workflow-02"
    )
    understanding = record.provisional_reference.label.understanding

    assert [
        competency.observed_skill for competency in understanding.competencies
    ] == ["Mapped referral workflow and proposed a revised checklist"]
    assert all(
        "proposed a revised checklist" in judgment.rationale
        for judgment in understanding.judgments
    )


def test_journal_peer_review_evaluation_is_publication_scoped():
    record = next(
        record
        for record in load_dataset()
        if record.review_id == "hr-synthetic-v1-research-peer-review-02"
    )
    understanding = record.provisional_reference.label.understanding

    assert [claim.category for claim in understanding.claims] == ["publication"]
    assert understanding.competencies == []
    evaluation = next(
        judgment
        for judgment in understanding.judgments
        if judgment.dimension == "evaluation"
    )
    assert evaluation.label == "externally_reviewed"
    assert "publication claim" in evaluation.rationale
    assert "not automatically to every applicant skill" in evaluation.rationale


def test_scoped_absences_are_preserved_in_fixture_metadata():
    fixture = json.loads(
        (
            ROOT / "tests/fixtures/understanding/synthetic_provisional_v1.json"
        ).read_text("utf-8")
    )
    cases_by_id = {case["id"]: case for case in fixture["cases"]}

    assert sum(
        any(
            absence.startswith("CONFIRMED_ABSENT:")
            for absence in case["confirmed_absence"]
        )
        for case in cases_by_id.values()
    ) == 19
    assert any(
        "Selecting or designing steel members in this course exercise" in absence
        for absence in cases_by_id[
            "hr-synthetic-v1-civil-beam-analysis-04"
        ]["confirmed_absence"]
    )
