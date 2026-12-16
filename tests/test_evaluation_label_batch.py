"""Blind batch integrity and cross-split source-risk regressions."""

import json
from collections import Counter

import pytest

from qa.evaluation_label_batch import (
    BATCH,
    blank_worksheets,
    build_batch,
    create_batch,
    reviewer_packet,
    similarity_audit,
    validate_batch_files,
)
from qa.frozen_evaluation import Membership, load_frozen, readiness
from qa.human_review_dataset import load_dataset


@pytest.fixture(scope="module")
def records():
    return load_dataset()


@pytest.fixture(scope="module")
def frozen():
    return load_frozen()


def test_balanced_batch_preserves_frozen_membership(records, frozen):
    batch = build_batch(frozen, records)
    selected = batch["cases"]
    by_id = {case.review_id: case for case in frozen.cases}
    assert len(selected) == 20
    assert len({item["blind_id"] for item in selected}) == 20
    assert len({item["review_id"] for item in selected}) == 20
    assert len({item["lineage_group"] for item in selected}) == 20
    assert Counter(item["domain"] for item in selected) == {
        domain: 2 for domain in {case.domain for case in frozen.cases}
    }
    assert Counter(str(item["review_id"])[-2:] for item in selected) == {
        f"{suffix:02d}": 5 for suffix in range(1, 5)
    }
    assert all(
        by_id[str(item["review_id"])].membership == Membership.EVALUATION
        and by_id[str(item["review_id"])].source_fingerprint
        == item["source_fingerprint"]
        for item in selected
    )
    assert batch["dispatch_status"] == "held_for_independence_decision"
    assert readiness(frozen, records, [])["evaluation_ready"] is False


def test_blind_packet_and_worksheets_use_sources_only(records, frozen):
    batch = build_batch(frozen, records)
    packet = reviewer_packet(batch, records)
    forms = [json.loads(line) for line in blank_worksheets(batch).splitlines()]
    by_id = {record.review_id: record for record in records}
    assert len(forms) == 20
    assert set(form["blind_id"] for form in forms) == {
        item["blind_id"] for item in batch["cases"]
    }
    for item in batch["cases"]:
        assert by_id[str(item["review_id"])].source.text in packet
        assert str(item["review_id"]) not in packet
        assert str(item["lineage_group"]) not in packet
    for form in forms:
        assert form["reviewer_id"] == ""
        assert form["independent_final_judgment"] is None
        assert form["source_first_attestation"] is None
    forbidden = ("provisional_reference", "model_prediction", "human_review")
    assert all(token not in packet for token in forbidden)
    assert all(token not in blank_worksheets(batch) for token in forbidden)
    sentinel = "SECRET CASE LABEL SENTINEL"
    changed = [
        record.model_copy(
            update={
                "provisional_reference": sentinel,
                "model_prediction": sentinel,
                "human_review": sentinel,
            }
        )
        for record in records
    ]
    assert reviewer_packet(batch, changed) == packet


def test_audit_records_known_overlap_and_no_declared_lineage_collision(records, frozen):
    audit = similarity_audit(frozen, records)
    assert audit["cross_split_declared_lineages"] == []
    assert audit["normalized_exact_source_pairs"] == []
    assert len(audit["shared_four_step_template_case_ids"]) == 80
    # Keep exact IDs out of Python tests: case-specific code is exposure evidence.
    assert len(audit["close_source_pairs"]) == 7
    assert max(
        pair["word_tfidf_cosine"] for pair in audit["close_source_pairs"]
    ) >= 0.59
    assert len(audit["cross_evaluation_lineage_surface_pairs"]) == 10


def test_saved_batch_is_reproducible_and_cannot_be_overwritten():
    batch = validate_batch_files()
    assert len(batch["cases"]) == 20
    assert (BATCH / "manifest.sha256").is_file()
    with pytest.raises(FileExistsError, match="refusing overwrite"):
        create_batch()
