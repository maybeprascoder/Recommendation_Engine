from qa.build_stage5_holdout import HOLDOUT_SIZE, OUTPUT, build_manifest
from qa.human_review_batch import BATCH_PATH, ReviewBatchManifest, load_review_batch
from qa.human_review_dataset import load_dataset


def test_independent_holdout_is_pending_and_disjoint_from_development_set() -> None:
    records = load_dataset()
    manifest = ReviewBatchManifest.model_validate_json(OUTPUT.read_text("utf-8"))
    assert manifest == build_manifest(records)
    assert len(manifest.cases) == HOLDOUT_SIZE

    development_ids = {case.review_id for case in load_review_batch(BATCH_PATH).cases}
    holdout_ids = {case.review_id for case in manifest.cases}
    assert development_ids.isdisjoint(holdout_ids)

    by_id = {record.review_id: record for record in records}
    assert all(
        by_id[review_id].human_review.status == "pending" for review_id in holdout_ids
    )
    assert all(
        by_id[review_id].human_review.final_label is None for review_id in holdout_ids
    )
