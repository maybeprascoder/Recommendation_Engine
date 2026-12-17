"""Prepare an allowlisted Stage 6 cloud bundle; never starts training locally."""

from __future__ import annotations

import argparse
import json
import zipfile
from hashlib import sha256
from pathlib import Path

from qa.frozen_evaluation import load_frozen
from qa.human_review_dataset import load_dataset
from qa.training_dataset import (
    OUTPUT as DATA,
)
from qa.training_dataset import (
    PartitionManifest,
    Split,
    validate_current,
    validate_export_files,
)
from unihive.understanding import SupportReview, UnderstandingDraft

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / "qa/experimental_training_v1"
CONFIG = EXPERIMENT / "run_config.json"
BUNDLE = EXPERIMENT / "stage6_cloud_bundle.zip"
DATA_FILES = (
    "manifest.json",
    "export_index.json",
    "provenance.jsonl",
    "train_understanding.jsonl",
    "train_support_review.jsonl",
    "validation_understanding.jsonl",
    "validation_support_review.jsonl",
)
CODE_FILES = (
    "cloud_run.py",
    "baseline_27b.json",
    "run_config.json",
    "requirements-cloud.txt",
)


def portable_sha256(path: Path) -> str:
    return sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def validated_snapshot() -> PartitionManifest:
    """Reject stale labels, evaluation contamination and edited SFT exports."""
    records = load_dataset()
    frozen = load_frozen()
    manifest = PartitionManifest.model_validate_json(
        (DATA / "manifest.json").read_text("utf-8")
    )
    validate_current(manifest, records, frozen)
    validate_export_files(manifest)
    counts = {
        split: sum(case.split == split for case in manifest.cases)
        for split in (Split.TRAIN, Split.VALIDATION)
    }
    if counts != {Split.TRAIN: 23, Split.VALIDATION: 6}:
        raise ValueError("Experimental v1 requires the frozen 23/6 case partition")
    if any(
        case.eligible and case.exposure_status != "previously_exposed"
        for case in manifest.cases
    ):
        raise ValueError("Unexpected exposure metadata in experimental cohort")
    return manifest


def validate_config(config: dict[str, object]) -> None:
    if config.get("schema_version") != "experimental-sft-run-v1":
        raise ValueError("Unknown experimental run schema")
    if (
        config.get("experimental_only") is not True
        or config.get("production_promotion_allowed") is not False
    ):
        raise ValueError("Production promotion is forbidden for this run")
    if config.get("dataset_manifest_sha256") != portable_sha256(DATA / "manifest.json"):
        raise ValueError("Experimental manifest digest mismatch")
    if config.get("export_index_sha256") != portable_sha256(DATA / "export_index.json"):
        raise ValueError("Experimental export digest mismatch")
    if (
        config.get("evaluation_v1_allowed") is not False
        or config.get("evaluation_v2_allowed") is not False
    ):
        raise ValueError("Evaluation data must be excluded")


def build_bundle(destination: Path = BUNDLE) -> Path:
    validated_snapshot()
    config = json.loads(CONFIG.read_text("utf-8"))
    validate_config(config)
    schemas = {
        "understanding.schema.json": UnderstandingDraft.model_json_schema(),
        "support_review.schema.json": SupportReview.model_json_schema(),
    }
    files: dict[str, bytes] = {
        f"data/{name}": (DATA / name).read_bytes() for name in DATA_FILES
    }
    files.update({name: (EXPERIMENT / name).read_bytes() for name in CODE_FILES})
    files.update(
        {
            f"schemas/{name}": (json.dumps(schema, sort_keys=True) + "\n").encode()
            for name, schema in schemas.items()
        }
    )
    # The cloud receives only the 29 reviewed candidate cases and metadata,
    # never the 500-case canonical file or pre-existing local review artifacts.
    if any("human_review_cases.jsonl" in name for name in files):
        raise ValueError("Canonical review dataset must not be uploaded")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, content in sorted(files.items()):
            item = zipfile.ZipInfo(name, date_time=(2026, 10, 16, 0, 0, 0))
            item.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(item, content)
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", action="store_true")
    args = parser.parse_args()
    validated_snapshot()
    config = json.loads(CONFIG.read_text("utf-8"))
    validate_config(config)
    summary: dict[str, object] = {"validated_cases": 29, "train": 23, "validation": 6}
    if args.bundle:
        summary["bundle"] = str(build_bundle())
        summary["bundle_sha256"] = sha256(BUNDLE.read_bytes()).hexdigest()
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
