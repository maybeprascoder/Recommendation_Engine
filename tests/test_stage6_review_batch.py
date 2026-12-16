"""Development review batch eligibility and answer-blind packet checks."""

import json
from collections import Counter

from qa.human_review_dataset import load_dataset
from qa.stage6_review_batch import OUTPUT, artifacts, build_batch, reviewer_packet


def test_review_batch_is_current_balanced_and_unlabeled():
    records = load_dataset()
    batch = build_batch(records)
    selected = batch["cases"]
    assert len(selected) == 60
    assert set(Counter(case["domain"] for case in selected).values()) == {6}
    assert len({case["lineage_group"] for case in selected}) == 37
    assert all(case["frozen_membership"] != "evaluation" for case in selected)
    by_id = {record.review_id: record for record in records}
    assert all(
        by_id[case["review_id"]].human_review.status == "pending"
        and by_id[case["review_id"]].human_review.final_label is None
        for case in selected
    )
    for name, content in artifacts().items():
        assert (OUTPUT / name).read_text("utf-8") == content


def test_reviewer_materials_ignore_answer_fields():
    records = load_dataset()
    batch = build_batch(records)
    original = reviewer_packet(batch, records)
    sentinel = "SECRET PROVISIONAL OR MODEL ANSWER"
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
    assert reviewer_packet(batch, changed) == original
    assert sentinel not in original
    assert "hr-stage4b-" not in original
    worksheets = (OUTPUT / "blank_worksheets.jsonl").read_text("utf-8")
    rows = [json.loads(line) for line in worksheets.splitlines()]
    assert len(rows) == 60
    assert all(row["independent_judgment"] is None for row in rows)
    assert "hr-stage4b-" not in worksheets
