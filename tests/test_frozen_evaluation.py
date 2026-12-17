"""Leakage, freeze integrity, blind review, and readiness boundary regressions."""

import json
from collections import Counter
from datetime import UTC, datetime

import pytest

from qa.frozen_evaluation import (
    OUTPUT,
    IndependentReview,
    Membership,
    build_manifest,
    digest,
    discover_exposure,
    freeze,
    load_frozen,
    readiness,
    reject_reserved_sources,
    review_packet,
    validate_manifest,
    validate_partitions,
)
from qa.human_review_dataset import DATASET_PATH, ROOT, HumanReview, load_dataset
from qa.run_human_review_diagnostics import select_records


@pytest.fixture(scope="module")
def records():
    return load_dataset()


@pytest.fixture(scope="module")
def manifest():
    return load_frozen()


def test_frozen_counts_and_whole_lineages(records, manifest):
    assert len(records) == 500
    assert len({c.lineage_group for c in manifest.cases}) == 134
    assert Counter(c.membership for c in manifest.cases) == {
        Membership.EVALUATION: 80,
        Membership.DEVELOPMENT: 112,
        Membership.RESERVE: 308,
    }
    evaluation = [c for c in manifest.cases if c.membership == Membership.EVALUATION]
    assert len({c.lineage_group for c in evaluation}) == 20
    assert set(Counter(c.domain for c in evaluation).values()) == {8}
    assert sum(bool(c.direct_exposure) for c in manifest.cases) == 103
    assert sum(r.human_review.status == "adjudicated" for r in records) == 29
    validate_manifest(manifest, records)


def test_legacy_holdout_is_exposed_and_never_evaluation(manifest):
    legacy = json.loads(
        (ROOT / "qa/stage5_independent_evaluation_holdout.json").read_text("utf-8")
    )
    cases = {c.review_id: c for c in manifest.cases}
    assert len(legacy["cases"]) == 25
    for item in legacy["cases"]:
        case = cases[item["review_id"]]
        assert case.membership == Membership.DEVELOPMENT
        assert case.exposure_status == "previously_exposed"


def test_selection_is_reproducible_without_answer_based_sampling(records, manifest):
    exposure = {c.review_id: c.direct_exposure for c in manifest.cases}
    assert build_manifest(list(reversed(records)), exposure) == manifest


def test_lineage_sibling_inherits_exclusion(manifest):
    inherited = [
        c for c in manifest.cases if c.exposed_lineage_members and not c.direct_exposure
    ]
    assert len(inherited) == 9
    assert all(c.membership == Membership.DEVELOPMENT for c in inherited)


def test_cross_split_lineage_is_rejected(manifest):
    cases = list(manifest.cases)
    i = next(i for i, c in enumerate(cases) if c.membership == Membership.EVALUATION)
    cases[i] = cases[i].model_copy(update={"split": "train"})
    with pytest.raises(ValueError, match="Cross-split lineage"):
        validate_partitions(cases)


@pytest.mark.parametrize("cross_split", [False, True])
def test_duplicate_fingerprints_rejected_even_with_distinct_lineages(
    manifest, cross_split
):
    a = manifest.cases[0]
    b = manifest.cases[-1].model_copy(
        update={
            "source_fingerprint": a.source_fingerprint,
            "lineage_group": "different-declared-lineage",
            "split": "train" if cross_split else a.split,
        }
    )
    with pytest.raises(ValueError, match="Duplicate source fingerprint"):
        validate_partitions([a, b])


def test_dataset_loader_rejects_duplicate_fingerprint(records, tmp_path):
    a = records[0].model_dump(mode="json")
    b = records[1].model_dump(mode="json")
    b["leakage_control"]["source_fingerprint"] = a["leakage_control"][
        "source_fingerprint"
    ]
    path = tmp_path / "duplicate.jsonl"
    path.write_text(json.dumps(a) + "\n" + json.dumps(b), "utf-8")
    with pytest.raises(ValueError, match="Duplicate source fingerprint"):
        load_dataset(path)


def test_entire_lineage_cannot_be_reassigned_after_freeze(records, manifest):
    group = next(
        c.lineage_group for c in manifest.cases if c.membership == Membership.EVALUATION
    )
    changed = [
        r.model_copy(
            update={
                "leakage_control": r.leakage_control.model_copy(
                    update={"split": "train"}
                )
            }
        )
        if r.leakage_control.lineage_group == group
        else r
        for r in records
    ]
    with pytest.raises(ValueError, match="Frozen split changed"):
        validate_manifest(manifest, changed)


def test_existing_final_labels_cannot_change(records, manifest):
    changed = list(records)
    i = next(i for i, r in enumerate(records) if r.human_review.status == "adjudicated")
    changed[i] = records[i].model_copy(
        update={
            "human_review": records[i].human_review.model_copy(
                update={"notes": ["changed"]}
            )
        }
    )
    with pytest.raises(ValueError, match="Existing human-final review changed"):
        validate_manifest(manifest, changed)


def test_source_reference_changes_and_missing_cases_rejected(records, manifest):
    changed = list(records)
    changed[0] = records[0].model_copy(
        update={"source": records[0].source.model_copy(update={"text": "changed"})}
    )
    with pytest.raises(ValueError, match="Frozen source/reference/lineage changed"):
        validate_manifest(manifest, changed)
    with pytest.raises(ValueError, match="Frozen dataset membership changed"):
        validate_manifest(manifest, records[:-1])


def test_no_silent_overwrite_or_membership_mutation(records, manifest, tmp_path):
    data = tmp_path / "data.jsonl"
    original = DATASET_PATH.read_bytes()
    data.write_bytes(original)
    target = tmp_path / "frozen"
    freeze(records, manifest, target, data)
    assert data.read_bytes() == original
    assert load_frozen(target) == manifest
    with pytest.raises(FileExistsError, match="refusing overwrite"):
        freeze(records, manifest, target, data)
    path = target / "manifest.json"
    path.write_text(path.read_text("utf-8").replace('"test"', '"train"', 1), "utf-8")
    with pytest.raises(ValueError, match="Frozen manifest digest changed"):
        load_frozen(target)


def test_packet_contains_sources_without_answers_or_exposure_hints(records, manifest):
    packet = review_packet(manifest, records)
    assert packet == (OUTPUT / "review_packet.md").read_text("utf-8")
    ids = {c.review_id for c in manifest.cases if c.membership == Membership.EVALUATION}
    assert packet.count("### Independent worksheet") == 80
    for record in records:
        if record.review_id in ids:
            assert record.source.text in packet
    sentinel = "SECRET ANSWER MUST NEVER APPEAR"
    changed = [
        r.model_copy(
            update={
                "provisional_reference": sentinel,
                "model_prediction": sentinel,
                "human_review": sentinel,
            }
        )
        for r in records
    ]
    assert review_packet(manifest, changed) == packet
    assert sentinel not in packet
    assert "provisional_reference" not in packet
    assert "exposed_lineage_members" not in packet


def test_membership_does_not_establish_readiness(records, manifest):
    status = readiness(manifest, records, [])
    assert status["membership_frozen"] is True
    assert status["evaluation_ready"] is False
    assert status["remaining_review_cases"] == 80


def test_final_label_requires_matching_independent_blind_review(records, manifest):
    case = next(c for c in manifest.cases if c.membership == Membership.EVALUATION)
    record = next(r for r in records if r.review_id == case.review_id)
    # Controlled test-only label; no real dataset write or automatic promotion.
    human = HumanReview(
        status="adjudicated",
        reviewer_id="independent-test-reviewer",
        reviewed_at=datetime(2026, 10, 17, tzinfo=UTC),
        final_label=record.provisional_reference.label,
        uncertain_fields=[],
        disputed_fields=[],
        notes=[],
    )
    reviewed = record.model_copy(update={"human_review": human})
    single = manifest.model_copy(update={"cases": [case]})
    assert readiness(single, [reviewed], [])["evaluation_ready"] is False
    attestation = IndependentReview(
        review_id=case.review_id,
        reviewer_id=human.reviewer_id,
        reviewed_at=human.reviewed_at,
        final_label_sha256=digest(human.final_label.model_dump(mode="json")),
        manifest_sha256=digest(single.model_dump(mode="json")),
        source_first=True,
        answers_hidden=True,
        independent_of_development=True,
    )
    assert readiness(single, [reviewed], [attestation])["evaluation_ready"] is True
    for update in (
        {"answers_hidden": False},
        {"source_first": False},
        {"independent_of_development": False},
        {"final_label_sha256": "bad"},
        {"manifest_sha256": "bad"},
        {"reviewer_id": "wrong"},
    ):
        assert (
            readiness(single, [reviewed], [attestation.model_copy(update=update)])[
                "evaluation_ready"
            ]
            is False
        )
    excluded = single.model_copy(
        update={"independent_reviewers_excluded": [human.reviewer_id]}
    )
    assert readiness(excluded, [reviewed], [attestation])["evaluation_ready"] is False


def test_failed_diagnostics_and_fingerprint_aliases_count_as_exposure(
    records,
    manifest,
    tmp_path,
):
    case = next(c for c in manifest.cases if c.membership == Membership.EVALUATION)
    qa = tmp_path / "qa"
    qa.mkdir()
    (qa / "failed.json").write_text(
        json.dumps(
            {
                "review_id": "unrecognized-alias",
                "source_sha256": case.source_fingerprint,
                "status": "structural_failure",
                "raw_calls": [],
            }
        ),
        "utf-8",
    )
    exposure = discover_exposure(records, tmp_path)
    assert exposure[case.review_id]
    with pytest.raises(ValueError, match="New evaluation exposure"):
        validate_manifest(manifest, records, exposure)


@pytest.mark.parametrize(
    "answer_field", ["model_prediction", "final_label", "diagnostic_output"]
)
def test_training_partition_metadata_only_is_not_exposure(
    records, manifest, tmp_path, answer_field
):
    case = next(c for c in manifest.cases if c.membership == Membership.EVALUATION)
    folder = tmp_path / "qa/training_dataset_v1"
    folder.mkdir(parents=True)
    path = folder / "manifest.json"
    payload = json.loads(
        (ROOT / "qa/training_dataset_v1/manifest.json").read_text("utf-8")
    )
    path.write_text(json.dumps(payload), "utf-8")
    exposure = discover_exposure(records, tmp_path)
    assert not exposure[case.review_id]
    validate_manifest(manifest, records, exposure)

    entry = next(
        item for item in payload["cases"] if item["review_id"] == case.review_id
    )
    entry[answer_field] = {"review_id": case.review_id, "answer": "synthetic"}
    path.write_text(json.dumps(payload), "utf-8")
    exposure = discover_exposure(records, tmp_path)
    assert any(
        e.path == "qa/training_dataset_v1/manifest.json"
        for e in exposure[case.review_id]
    )
    with pytest.raises(ValueError, match="New evaluation exposure"):
        validate_manifest(manifest, records, exposure)

    entry.pop(answer_field)
    entry["source_fixture"] = case.review_id
    path.write_text(json.dumps(payload), "utf-8")
    exposure = discover_exposure(records, tmp_path)
    assert any(
        e.path == "qa/training_dataset_v1/manifest.json"
        for e in exposure[case.review_id]
    )


def test_diagnostics_exclude_evaluation_even_from_all(records, manifest):
    selected = select_records(records, [], "all")
    assert len(selected) == 420
    held_out = next(r for r in records if r.leakage_control.split == "test")
    with pytest.raises(ValueError, match="reserved evaluation"):
        select_records(records, [held_out.review_id], "manifest")
    with pytest.raises(ValueError, match="Frozen evaluation sources"):
        reject_reserved_sources([held_out.source.text])


def test_refresh_cannot_overwrite_frozen_labels_or_splits(tmp_path):
    from qa.import_synthetic_provisional_cases import write_import

    with pytest.raises(ValueError, match="Cannot refresh"):
        write_import(tmp_path / "nonexistent.jsonl")
