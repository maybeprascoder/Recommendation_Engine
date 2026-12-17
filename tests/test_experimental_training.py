"""No-GPU regressions for the experimental cloud training boundary."""

import json
import sys
import zipfile
from types import ModuleType

import pytest

from qa.experimental_training import (
    CONFIG,
    build_bundle,
    validate_config,
    validated_snapshot,
)
from qa.experimental_training_v1 import cloud_run


@pytest.fixture(scope="module")
def snapshot():
    return validated_snapshot()


def test_experimental_snapshot_excludes_evaluation_and_pending(snapshot):
    assert len(snapshot.cases) == 500
    assert sum(case.eligible for case in snapshot.cases) == 29
    assert sum(case.split == "train" for case in snapshot.cases) == 23
    assert sum(case.split == "validation" for case in snapshot.cases) == 6


def test_config_rejects_promotion_and_dataset_drift():
    config = json.loads(CONFIG.read_text("utf-8"))
    validate_config(config)
    with pytest.raises(ValueError, match="Production promotion"):
        validate_config({**config, "production_promotion_allowed": True})
    with pytest.raises(ValueError, match="manifest digest"):
        validate_config({**config, "dataset_manifest_sha256": "0" * 64})
    with pytest.raises(ValueError, match="Evaluation data"):
        validate_config({**config, "evaluation_v1_allowed": True})


def test_bundle_contains_only_allowlisted_reviewed_data(
    tmp_path, snapshot, monkeypatch
):
    destination = build_bundle(tmp_path / "cloud.zip")
    with zipfile.ZipFile(destination) as archive:
        names = set(archive.namelist())
        assert "data/train_understanding.jsonl" in names
        assert "data/validation_support_review.jsonl" in names
        assert "schemas/understanding.schema.json" in names
        assert "human_review_cases.jsonl" not in " ".join(names)
        archive.extractall(tmp_path / "unpacked")
    monkeypatch.setattr(cloud_run, "DATA", tmp_path / "unpacked/data")
    monkeypatch.setattr(cloud_run, "SCHEMAS", tmp_path / "unpacked/schemas")
    config = json.loads((tmp_path / "unpacked/run_config.json").read_text("utf-8"))
    examples = cloud_run.verify_bundle(config)
    assert {name: len(batch) for name, batch in examples.items()} == {
        "train_understanding": 23,
        "train_support_review": 23,
        "validation_understanding": 6,
        "validation_support_review": 6,
    }
    path = tmp_path / "unpacked/data/train_understanding.jsonl"
    path.write_text(path.read_text("utf-8") + "\n", "utf-8")
    with pytest.raises(ValueError, match="Export changed"):
        cloud_run.verify_bundle(config)


def test_response_only_token_mask_and_no_truncation():
    class FakeTokenizer:
        def apply_chat_template(self, messages, **_kwargs):
            return "PROMPT-answer" if len(messages) == 3 else "PROMPT-"

        def __call__(self, text, **_kwargs):
            return {"input_ids": [ord(char) for char in text]}

    example = {
        "messages": [{"role": "system"}, {"role": "user"}, {"role": "assistant"}]
    }
    item = cloud_run.tokenized(example, FakeTokenizer(), limit=20)
    assert item["labels"][:7] == [-100] * 7
    assert item["labels"][7:] == [ord(char) for char in "answer"]
    with pytest.raises(ValueError, match="truncation forbidden"):
        cloud_run.tokenized(example, FakeTokenizer(), limit=10)


def test_exact_citation_walker_does_not_infer_semantic_support():
    value = {"claims": [{"citations": [{"document_id": "source", "quote": "Exact"}]}]}
    assert cloud_run._citations(value) == [{"document_id": "source", "quote": "Exact"}]


def test_one_step_excludes_validation_before_tokenization(monkeypatch, tmp_path):
    # Stop before loading a model; even tokenizer preflight must not see holdouts.
    for name, attributes in {
        "torch": [],
        "torch.utils.data": ["Dataset"],
        "peft": ["LoraConfig", "get_peft_model", "prepare_model_for_kbit_training"],
        "transformers": ["Trainer", "TrainingArguments", "set_seed"],
    }.items():
        module = ModuleType(name)
        for attribute in attributes:
            setattr(module, attribute, object)
        monkeypatch.setitem(sys.modules, name, module)

    class StopPreflight(Exception):
        pass

    def preflight(config, examples):
        assert set(examples) == {"train_understanding", "train_support_review"}
        raise StopPreflight

    monkeypatch.setattr(cloud_run, "tokenizer_preflight", preflight)
    examples = {
        "train_understanding": [],
        "train_support_review": [],
        "validation_understanding": object(),
        "validation_support_review": object(),
    }
    config = {"method": "qlora", "model_repository": "Qwen/Qwen3.5-9B"}
    with pytest.raises(StopPreflight):
        cloud_run.run_train(config, examples, tmp_path / "run", one_step=True)


def test_one_step_cli_dispatch(monkeypatch, tmp_path):
    config = tmp_path / "config.json"
    config.write_text("{}", encoding="utf-8")
    examples = {"train_understanding": []}
    monkeypatch.setattr(cloud_run, "verify_bundle", lambda _: examples)
    calls = []
    monkeypatch.setattr(
        cloud_run, "run_train", lambda *args, **kwargs: calls.append((args, kwargs))
    )
    output = tmp_path / "run"
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "cloud_run.py",
            "train",
            "--config",
            str(config),
            "--output",
            str(output),
            "--one-step",
        ],
    )
    cloud_run.main()
    assert calls == [(({}, examples, output), {"one_step": True})]
