"""Stage 6 gates for reviewed-label SFT exports and lineage partitions."""

import json
from collections import Counter

import pytest

from qa.evaluation_v2 import CollectionProvenance, EvaluationCase, EvidenceDocument
from qa.frozen_evaluation import Membership, load_frozen
from qa.human_review_dataset import HumanReview, ReviewLabel, load_dataset
from qa.training_dataset import (
    OUTPUT,
    PartitionManifest,
    Split,
    _example,
    build_manifest,
    export,
    validate_current,
    validate_export_files,
    validate_partition,
)
from unihive.understanding import SupportReview, SupportVerdict


@pytest.fixture(scope="module")
def stage6():
    records = load_dataset()
    v1 = load_frozen()
    manifest = PartitionManifest.model_validate_json(
        (OUTPUT / "manifest.json").read_text("utf-8")
    )
    return records, v1, manifest


def test_current_partition_and_exclusions(stage6):
    records, v1, manifest = stage6
    validate_current(manifest, records, v1)
    assert len(manifest.cases) == 500
    assert Counter(case.split for case in manifest.cases) == {
        Split.TRAIN: 23,
        Split.VALIDATION: 6,
        Split.EXCLUDED_PENDING_LABEL: 391,
        Split.EXCLUDED_EVALUATION_V1: 80,
    }
    assert len(manifest.validation_lineages) == 4
    train_domains = {
        case.domain for case in manifest.cases if case.split == Split.TRAIN
    }
    approved_domains = {case.domain for case in manifest.cases if case.eligible}
    assert train_domains == approved_domains
    assert all(
        case.v1_membership == Membership.DEVELOPMENT
        for case in manifest.cases
        if case.eligible
    )
    assert build_manifest(list(reversed(records)), v1) == manifest


def test_cross_split_lineage_and_fingerprint_rejected(stage6):
    _, _, manifest = stage6
    cases = list(manifest.cases)
    train = next(i for i, c in enumerate(cases) if c.split == Split.TRAIN)
    validation = next(c for c in cases if c.split == Split.VALIDATION)
    cases[train] = cases[train].model_copy(
        update={"lineage_group": validation.lineage_group}
    )
    with pytest.raises(ValueError, match="Cross-split source-lineage"):
        validate_partition(manifest.model_copy(update={"cases": cases}))
    cases[train] = cases[train].model_copy(
        update={"source_fingerprint": validation.source_fingerprint}
    )
    with pytest.raises(ValueError, match="Duplicate source fingerprint"):
        validate_partition(manifest.model_copy(update={"cases": cases}))


def test_pending_and_evaluation_cannot_enter_training(stage6):
    _, _, manifest = stage6
    cases = list(manifest.cases)
    pending = next(
        i for i, c in enumerate(cases) if c.split == Split.EXCLUDED_PENDING_LABEL
    )
    cases[pending] = cases[pending].model_copy(update={"split": Split.TRAIN})
    with pytest.raises(ValueError, match="Missing or unapproved"):
        validate_partition(manifest.model_copy(update={"cases": cases}))
    cases = list(manifest.cases)
    evaluation = next(
        i for i, c in enumerate(cases) if c.split == Split.EXCLUDED_EVALUATION_V1
    )
    cases[evaluation] = cases[evaluation].model_copy(update={"split": Split.TRAIN})
    with pytest.raises(ValueError, match="Missing or unapproved|Evaluation v1"):
        validate_partition(manifest.model_copy(update={"cases": cases}))


def test_export_is_schema_conformant_and_provenance_linked(stage6, tmp_path):
    records, v1, manifest = stage6
    counts = export(manifest, records, v1, directory=tmp_path)
    validate_export_files(manifest, tmp_path)
    assert counts == {"train": 23, "validation": 6}
    provenance = [
        json.loads(line)
        for line in (tmp_path / "provenance.jsonl").read_text("utf-8").splitlines()
    ]
    assert len(provenance) == 58
    assert len({row["example_id"] for row in provenance}) == 58
    for split, count in counts.items():
        for task in ("understanding", "support_review"):
            rows = [
                json.loads(line)
                for line in (tmp_path / f"{split}_{task}.jsonl")
                .read_text("utf-8")
                .splitlines()
            ]
            assert len(rows) == count
            for row in rows:
                assert [message["role"] for message in row["messages"]] == [
                    "system", "user", "assistant"
                ]
                assert "provisional_reference" not in json.dumps(row)
                assert "model_prediction" not in json.dumps(row)
                assert "admission_probability" not in json.dumps(row)
                assert json.loads(row["messages"][2]["content"])
    path = tmp_path / "train_understanding.jsonl"
    path.write_text(path.read_text("utf-8") + "\n", "utf-8")
    with pytest.raises(ValueError, match="SFT export file changed"):
        validate_export_files(manifest, tmp_path)


def test_invalid_citation_and_unsupported_target_rejected(stage6):
    records, _, _ = stage6
    record = next(r for r in records if r.human_review.final_label is not None)
    human = record.human_review
    assert human.final_label is not None
    label = human.final_label
    altered = label.model_dump(mode="json")
    altered["understanding"]["claims"][0]["citations"][0]["quote"] = "NOT IN SOURCE"
    bad_label = ReviewLabel.model_validate(altered)
    bad = record.model_copy(
        update={"human_review": human.model_copy(update={"final_label": bad_label})}
    )
    with pytest.raises(ValueError, match="Citation"):
        _example(bad, "understanding", "instructions")

    checks = list(label.support_review.checks)
    checks[0] = checks[0].model_copy(update={"verdict": SupportVerdict.UNSUPPORTED})
    unsafe_label = label.model_copy(
        update={
            "support_review": SupportReview(
                checks=checks,
                duplicate_groups=label.support_review.duplicate_groups,
            )
        }
    )
    unsafe = record.model_copy(
        update={"human_review": human.model_copy(update={"final_label": unsafe_label})}
    )
    with pytest.raises(ValueError, match="unsupported or uncertain"):
        _example(unsafe, "understanding", "instructions")
    review_example = _example(unsafe, "support_review", "instructions")
    review_target = json.loads(review_example["messages"][2]["content"])
    assert review_target["checks"][0]["verdict"] == "unsupported"


def test_saved_manifest_rejects_changed_human_review(stage6):
    records, v1, manifest = stage6
    record = next(r for r in records if r.human_review.final_label is not None)
    changed_review = HumanReview(
        status="pending",
        reviewer_id=None,
        reviewed_at=None,
        final_label=None,
        uncertain_fields=[],
        disputed_fields=[],
        notes=[],
    )
    altered = [
        r.model_copy(update={"human_review": changed_review})
        if r.review_id == record.review_id
        else r
        for r in records
    ]
    with pytest.raises(ValueError, match="human-final review changed"):
        validate_current(manifest, altered, v1)


def test_v2_exact_source_collision_rejected(stage6, monkeypatch):
    records, v1, _ = stage6
    source = records[0]
    case = EvaluationCase.model_construct(
        provenance=CollectionProvenance.model_construct(lineage_key="new-lineage"),
        documents=[
            EvidenceDocument.model_construct(
                text_sha256=source.source.text_sha256,
                anonymized_text=source.source.text,
            )
        ],
    )
    monkeypatch.setattr("qa.training_dataset._v2_cases", lambda path: [case])
    with pytest.raises(ValueError, match="Evaluation v2 source contaminates"):
        build_manifest(records, v1)
