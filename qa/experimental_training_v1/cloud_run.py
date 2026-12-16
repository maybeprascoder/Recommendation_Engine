"""Cloud-only experimental QLoRA and paired development benchmark.

This script is bundled with an allowlisted Stage 6 snapshot. It never imports
or changes the deterministic scoring engine. Do not run it on production data.
"""

from __future__ import annotations

import argparse
import gc
import importlib.metadata
import json
import math
import statistics
import time
from hashlib import sha256
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
SCHEMAS = ROOT / "schemas"


def file_sha(path: Path) -> str:
    return sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def object_sha(value: object) -> str:
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return sha256(raw.encode("utf-8")).hexdigest()


def rows(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in path.read_text("utf-8").splitlines()
        if line.strip()
    ]


def verify_bundle(config: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    """Reject edits, leakage, split drift and missing provenance before GPU use."""
    if (
        config.get("experimental_only") is not True
        or config.get("production_promotion_allowed") is not False
        or config.get("evaluation_v1_allowed") is not False
        or config.get("evaluation_v2_allowed") is not False
    ):
        raise ValueError("Experimental/evaluation boundary changed")
    if (
        file_sha(DATA / "manifest.json") != config["dataset_manifest_sha256"]
        or file_sha(DATA / "export_index.json") != config["export_index_sha256"]
    ):
        raise ValueError("Dataset snapshot changed")
    manifest = json.loads((DATA / "manifest.json").read_text("utf-8"))
    index = json.loads((DATA / "export_index.json").read_text("utf-8"))
    if object_sha(manifest) != index["partition_manifest_sha256"]:
        raise ValueError("Export index points at a different manifest")
    for name, expected in index["files"].items():
        if file_sha(DATA / name) != expected:
            raise ValueError(f"Export changed: {name}")
    permitted = {
        case["review_id"]: case
        for case in manifest["cases"]
        if case["split"] in ("train", "validation")
    }
    if len(permitted) != 29 or index["counts"] != {"train": 23, "validation": 6}:
        raise ValueError("The experimental partition must remain 23/6")
    if any(
        case["v1_membership"] != "development_exposed"
        or case["review_status"] != "adjudicated"
        or not case["final_label_sha256"]
        for case in permitted.values()
    ):
        raise ValueError("Unapproved or evaluation example in training bundle")
    train = {c["lineage_group"] for c in permitted.values() if c["split"] == "train"}
    validation = {
        c["lineage_group"] for c in permitted.values() if c["split"] == "validation"
    }
    if train & validation:
        raise ValueError("Cross-split source-lineage overlap")
    fingerprints = [case["source_fingerprint"] for case in permitted.values()]
    if len(fingerprints) != len(set(fingerprints)):
        raise ValueError("Duplicate training source fingerprint")
    provenance = rows(DATA / "provenance.jsonl")
    by_key = {(p["split"], p["task"], p["review_id"]): p for p in provenance}
    if len(by_key) != len(provenance):
        raise ValueError("Duplicate example provenance")
    result: dict[str, list[dict[str, Any]]] = {}
    observed: set[tuple[str, str, str]] = set()
    for split in ("train", "validation"):
        for task in ("understanding", "support_review"):
            name = f"{split}_{task}"
            examples = rows(DATA / f"{name}.jsonl")
            if len(examples) != index["task_counts"][f"{split}:{task}"]:
                raise ValueError("Task export count changed")
            source_rows = [
                p for p in provenance if p["split"] == split and p["task"] == task
            ]
            if len(source_rows) != len(examples):
                raise ValueError("Example provenance count changed")
            for example, source in zip(examples, source_rows, strict=True):
                case = permitted.get(source["review_id"])
                key = (split, task, source["review_id"])
                if case is None or case["split"] != split or key in observed:
                    raise ValueError("Training/evaluation contamination")
                observed.add(key)
                if (
                    source["example_sha256"] != object_sha(example)
                    or source["source_fingerprint"] != case["source_fingerprint"]
                    or source["final_label_sha256"] != case["final_label_sha256"]
                    or [m["role"] for m in example["messages"]]
                    != ["system", "user", "assistant"]
                    or "provisional_reference" in json.dumps(example)
                    or "model_prediction" in json.dumps(example)
                ):
                    raise ValueError("Example integrity or provisional-label leakage")
                payload = json.loads(example["messages"][1]["content"])
                if not payload["documents"] or not payload["citation_passages"]:
                    raise ValueError("Missing source-first evidence")
                if task == "support_review" and not payload.get("draft"):
                    raise ValueError("SupportReview input lacks reviewed draft")
            result[name] = examples
    if len(observed) != len(provenance):
        raise ValueError("Unmatched example provenance")
    return result


def tokenized(
    example: dict[str, Any], tokenizer: Any, limit: int
) -> dict[str, list[int]]:
    messages = example["messages"]
    prompt = tokenizer.apply_chat_template(
        messages[:2], tokenize=False, add_generation_prompt=True, enable_thinking=False
    )
    full = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=False, enable_thinking=False
    )
    if not full.startswith(prompt):
        raise ValueError("Chat template does not preserve prompt/completion boundary")
    prompt_ids = tokenizer(prompt, add_special_tokens=False)["input_ids"]
    full_ids = tokenizer(full, add_special_tokens=False)["input_ids"]
    if full_ids[: len(prompt_ids)] != prompt_ids or len(full_ids) <= len(prompt_ids):
        raise ValueError("Token boundary changed; response-only loss is unsafe")
    if len(full_ids) > limit:
        raise ValueError(f"Example has {len(full_ids)} tokens; truncation forbidden")
    return {
        "input_ids": full_ids,
        "attention_mask": [1] * len(full_ids),
        "labels": [-100] * len(prompt_ids) + full_ids[len(prompt_ids) :],
    }


def tokenizer_preflight(
    config: dict[str, Any], examples: dict[str, list[dict[str, Any]]]
) -> tuple[Any, dict[str, int]]:
    from transformers import AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(
        config["model_repository"], revision=config["model_revision"]
    )
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    lengths = {
        name: max(
            len(
                tokenized(example, tokenizer, config["max_sequence_tokens"])[
                    "input_ids"
                ]
            )
            for example in batch
        )
        for name, batch in examples.items()
    }
    return tokenizer, lengths


def load_model(config: dict[str, Any]) -> Any:
    import torch
    from transformers import BitsAndBytesConfig, Qwen3_5ForCausalLM

    if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
        raise RuntimeError("A BF16-capable CUDA GPU is required")
    quant = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.bfloat16,
    )
    return Qwen3_5ForCausalLM.from_pretrained(
        config["model_repository"],
        revision=config["model_revision"],
        quantization_config=quant,
        dtype=torch.bfloat16,
        device_map="auto",
    )


def cloud_versions() -> dict[str, str]:
    packages = (
        "torch",
        "transformers",
        "peft",
        "accelerate",
        "bitsandbytes",
        "jsonschema",
    )
    return {name: importlib.metadata.version(name) for name in packages}


def run_train(
    config: dict[str, Any],
    examples: dict[str, list[dict[str, Any]]],
    output: Path,
    *,
    one_step: bool = False,
) -> None:
    import torch
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
    from torch.utils.data import Dataset
    from transformers import Trainer, TrainingArguments, set_seed

    if config["method"] != "qlora" or config["model_repository"] != "Qwen/Qwen3.5-9B":
        raise ValueError("This experimental trainer is pinned to Qwen3.5-9B QLoRA")
    if one_step:
        examples = {k: v for k, v in examples.items() if k.startswith("train_")}
    tokenizer, lengths = tokenizer_preflight(config, examples)
    set_seed(config["seed"])
    model = load_model(config)
    model.config.use_cache = False
    model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True)
    model = get_peft_model(
        model,
        LoraConfig(
            task_type="CAUSAL_LM",
            r=config["lora_rank"],
            lora_alpha=config["lora_alpha"],
            lora_dropout=config["lora_dropout"],
            target_modules=config["lora_targets"],
            bias="none",
        ),
    )
    train_rows = [
        tokenized(example, tokenizer, config["max_sequence_tokens"])
        for task in ("understanding", "support_review")
        for example in examples[f"train_{task}"]
    ]
    validation_rows = [
        tokenized(example, tokenizer, config["max_sequence_tokens"])
        for task in ("understanding", "support_review")
        for example in examples.get(f"validation_{task}", [])
    ]

    class Samples(Dataset):
        def __init__(self, data: list[dict[str, list[int]]]):
            self.data = data

        def __len__(self) -> int:
            return len(self.data)

        def __getitem__(self, index: int) -> dict[str, list[int]]:
            return self.data[index]

    def collate(batch: list[dict[str, list[int]]]) -> dict[str, Any]:
        width = max(len(item["input_ids"]) for item in batch)
        return {
            "input_ids": torch.tensor(
                [
                    item["input_ids"]
                    + [tokenizer.pad_token_id] * (width - len(item["input_ids"]))
                    for item in batch
                ]
            ),
            "attention_mask": torch.tensor(
                [
                    item["attention_mask"] + [0] * (width - len(item["input_ids"]))
                    for item in batch
                ]
            ),
            "labels": torch.tensor(
                [
                    item["labels"] + [-100] * (width - len(item["input_ids"]))
                    for item in batch
                ]
            ),
        }

    output.mkdir(parents=True, exist_ok=False)
    args = TrainingArguments(
        output_dir=str(output / "trainer"),
        num_train_epochs=config["epochs"],
        max_steps=1 if one_step else -1,
        per_device_train_batch_size=config["per_device_batch_size"],
        per_device_eval_batch_size=1,
        gradient_accumulation_steps=config["gradient_accumulation_steps"],
        learning_rate=config["learning_rate"],
        bf16=True,
        gradient_checkpointing=True,
        gradient_checkpointing_kwargs={"use_reentrant": False},
        eval_strategy="no" if one_step else "epoch",
        save_strategy="no",
        logging_steps=1,
        report_to=[],
        remove_unused_columns=False,
        seed=config["seed"],
        data_seed=config["seed"],
        optim="adamw_torch",
        dataloader_num_workers=0,
    )
    trainer = Trainer(
        model=model,
        args=args,
        train_dataset=Samples(train_rows),
        eval_dataset=Samples(validation_rows) if validation_rows else None,
        data_collator=collate,
    )
    start = time.perf_counter()
    result = trainer.train()
    validation_metrics = {} if one_step else trainer.evaluate()
    if one_step and trainer.state.global_step != 1:
        raise RuntimeError("One-step run did not complete exactly one optimizer step")
    if not math.isfinite(result.training_loss):
        raise RuntimeError("Training loss is not finite")
    wall_seconds = time.perf_counter() - start
    adapter = output / "adapter"
    trainer.save_model(str(adapter))
    tokenizer.save_pretrained(str(adapter))
    adapter_files = {
        path.name: sha256(path.read_bytes()).hexdigest()
        for path in sorted(adapter.iterdir())
        if path.is_file()
    }
    audit = {
        "experimental_only": True,
        "production_promotion_allowed": False,
        "run_id": config["run_id"],
        "config": config,
        "versions": cloud_versions(),
        "gpu": torch.cuda.get_device_name(0),
        "peak_gpu_bytes": torch.cuda.max_memory_allocated(),
        "max_input_tokens_by_task_split": lengths,
        "train_examples": len(train_rows),
        "validation_examples": len(validation_rows),
        "train_loss": result.training_loss,
        "optimizer_steps": trainer.state.global_step,
        "one_step": one_step,
        "validation_loss": validation_metrics.get("eval_loss"),
        "wall_seconds": wall_seconds,
        "trainer_log_history": trainer.state.log_history,
        "adapter_files_sha256": adapter_files,
    }
    if one_step:
        from peft import PeftModel, get_peft_model_state_dict

        expected = {
            key: value.detach().cpu().clone()
            for key, value in get_peft_model_state_dict(model).items()
        }
        del trainer, model
        gc.collect()
        torch.cuda.empty_cache()
        reloaded = PeftModel.from_pretrained(load_model(config), str(adapter))
        actual = get_peft_model_state_dict(reloaded)
        if expected.keys() != actual.keys() or any(
            not torch.equal(value, actual[key].detach().cpu())
            for key, value in expected.items()
        ):
            raise RuntimeError("Reloaded adapter weights differ from saved weights")
        reloaded.eval()
        batch = {
            key: value.to(reloaded.device)
            for key, value in collate([train_rows[0]]).items()
        }
        with torch.no_grad():
            reload_loss = reloaded(**batch).loss.item()
        if not math.isfinite(reload_loss):
            raise RuntimeError("Reloaded adapter forward loss is not finite")
        audit["adapter_reload"] = {
            "passed": True,
            "weights_equal": True,
            "training_example_forward_loss": reload_loss,
        }
    (output / "training_audit.json").write_text(json.dumps(audit, indent=2), "utf-8")


def _citations(value: object) -> list[dict[str, Any]]:
    if isinstance(value, dict):
        found = []
        if "document_id" in value and "quote" in value:
            found.append(value)
        for child in value.values():
            found.extend(_citations(child))
        return found
    if isinstance(value, list):
        return [citation for child in value for citation in _citations(child)]
    return []


def benchmark(
    config: dict[str, Any],
    examples: dict[str, list[dict[str, Any]]],
    output: Path,
    adapter: Path | None,
) -> None:
    import jsonschema
    import torch
    from peft import PeftModel

    tokenizer, lengths = tokenizer_preflight(config, examples)
    model = load_model(config)
    if adapter is not None:
        model = PeftModel.from_pretrained(model, str(adapter))
    model.eval()
    output.mkdir(parents=True, exist_ok=False)
    predictions: list[dict[str, Any]] = []
    blind: list[dict[str, Any]] = []
    schemas = {
        task: json.loads((SCHEMAS / f"{task}.schema.json").read_text("utf-8"))
        for task in ("understanding", "support_review")
    }
    provenance = rows(DATA / "provenance.jsonl")
    for task in ("understanding", "support_review"):
        sources = [
            row
            for row in provenance
            if row["split"] == "validation" and row["task"] == task
        ]
        for example, source in zip(
            examples[f"validation_{task}"], sources, strict=True
        ):
            prompt = tokenizer.apply_chat_template(
                example["messages"][:2],
                tokenize=False,
                add_generation_prompt=True,
                enable_thinking=False,
            )
            inputs = tokenizer(
                prompt, return_tensors="pt", add_special_tokens=False
            ).to(model.device)
            if len(inputs.input_ids[0]) >= config["max_sequence_tokens"]:
                raise ValueError("Prompt exceeds token budget")
            torch.cuda.synchronize()
            start = time.perf_counter()
            with torch.inference_mode():
                generated = model.generate(
                    **inputs,
                    do_sample=False,
                    max_new_tokens=config["max_new_tokens"],
                    pad_token_id=tokenizer.pad_token_id,
                )
            torch.cuda.synchronize()
            seconds = time.perf_counter() - start
            answer = tokenizer.decode(
                generated[0][inputs.input_ids.shape[1] :], skip_special_tokens=True
            ).strip()
            payload = json.loads(example["messages"][1]["content"])
            reference = json.loads(example["messages"][2]["content"])
            structured: dict[str, Any] | None = None
            schema_valid = False
            try:
                candidate = json.loads(answer)
                jsonschema.validate(candidate, schemas[task])
                structured = candidate
                schema_valid = True
            except (ValueError, jsonschema.ValidationError):
                pass
            citations_total = 0
            citations_exact = 0
            verdict_agreement: float | None = None
            if structured is not None and task == "understanding":
                documents = {doc["id"]: doc["text"] for doc in payload["documents"]}
                cited = _citations(structured)
                citations_total = len(cited)
                citations_exact = sum(
                    bool(c["quote"].strip())
                    and c["quote"] in documents.get(c["document_id"], "")
                    for c in cited
                )
            if structured is not None and task == "support_review":
                expected = {c["target_id"]: c["verdict"] for c in reference["checks"]}
                actual = {c["target_id"]: c["verdict"] for c in structured["checks"]}
                verdict_agreement = (
                    sum(actual.get(k) == v for k, v in expected.items()) / len(expected)
                    if expected
                    else float(not actual)
                )
            predictions.append(
                {
                    "task": task,
                    "review_id": source["review_id"],
                    "source_fingerprint": source["source_fingerprint"],
                    "latency_seconds": seconds,
                    "generated_tokens": generated.shape[1] - inputs.input_ids.shape[1],
                    "schema_valid": schema_valid,
                    "exact_citations": citations_exact,
                    "total_citations": citations_total,
                    "support_verdict_agreement": verdict_agreement,
                    "answer": answer,
                }
            )
            if task == "understanding":
                blind.append(
                    {
                        "review_id": source["review_id"],
                        "source_documents": payload["documents"],
                        "candidate_output": answer,
                        "reviewer_unsupported_claim_count": None,
                        "reviewer_notes": None,
                    }
                )
    duration = [p["latency_seconds"] for p in predictions]
    review_agreements = [
        p["support_verdict_agreement"]
        for p in predictions
        if p["support_verdict_agreement"] is not None
    ]
    citation_total = sum(p["total_citations"] for p in predictions)
    citation_exact = sum(p["exact_citations"] for p in predictions)
    metrics = {
        "experimental_only": True,
        "model_repository": config["model_repository"],
        "model_revision": config["model_revision"],
        "adapter": str(adapter) if adapter else None,
        "dataset_manifest_sha256": config["dataset_manifest_sha256"],
        "export_index_sha256": config["export_index_sha256"],
        "examples": len(predictions),
        "schema_compliance": sum(p["schema_valid"] for p in predictions)
        / len(predictions),
        "exact_citation_count": citation_exact,
        "citation_count": citation_total,
        "citation_accuracy": (
            citation_exact / citation_total if citation_total else None
        ),
        "support_review_verdict_agreement": (
            statistics.mean(review_agreements) if review_agreements else None
        ),
        "unsupported_claim_rate": None,
        "unsupported_claim_rate_reason": (
            "Requires blinded human adjudication of generated claims."
        ),
        "latency_median_seconds": statistics.median(duration),
        "latency_p95_seconds": sorted(duration)[math.ceil(0.95 * len(duration)) - 1],
        "max_input_tokens_by_task_split": lengths,
        "versions": cloud_versions(),
        "gpu": torch.cuda.get_device_name(0),
    }
    (output / "predictions.jsonl").write_text(
        "\n".join(json.dumps(p, ensure_ascii=False) for p in predictions) + "\n",
        "utf-8",
    )
    (output / "blind_claim_review.jsonl").write_text(
        "\n".join(json.dumps(p, ensure_ascii=False) for p in blind) + "\n", "utf-8"
    )
    (output / "metrics.json").write_text(json.dumps(metrics, indent=2), "utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("preflight", "train", "benchmark"))
    parser.add_argument("--config", type=Path, default=ROOT / "run_config.json")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--adapter", type=Path)
    parser.add_argument(
        "--one-step",
        action="store_true",
        help="Train one optimizer step on training data only, then reload",
    )
    args = parser.parse_args()
    if args.one_step and args.mode != "train":
        parser.error("--one-step requires train mode")
    config = json.loads(args.config.read_text("utf-8"))
    examples = verify_bundle(config)
    if args.mode == "preflight":
        _, lengths = tokenizer_preflight(config, examples)
        print(
            json.dumps({"preflight": "passed", "max_tokens": lengths}, sort_keys=True)
        )
    elif args.output is None:
        parser.error("--output is required for train and benchmark")
    elif args.mode == "train":
        run_train(config, examples, args.output, one_step=args.one_step)
    else:
        benchmark(config, examples, args.output, args.adapter)


if __name__ == "__main__":
    main()
