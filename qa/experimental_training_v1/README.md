# Stage 6 experimental cloud run

For a training-only smoke run, use the optional one-step mode after extracting
a freshly rebuilt bundle in the pinned Python 3.11/CUDA environment:

```bash
python cloud_run.py train --config run_config.json --output runs/one-step-v1 --one-step
```

This uses the normal QLoRA trainer with `max_steps=1`, preserving batch size and
gradient accumulation. It tokenizes and trains only eligible training examples;
internal validation is neither tokenized nor evaluated. After saving, it frees
the training model, loads the pinned base and saved adapter afresh, compares all
adapter tensors exactly, and checks finite forward loss on one training example.
`training_audit.json` records optimizer steps, training loss, and reload results.
An exception means the smoke run has not passed. This does not authorize a paid
job or establish benchmark readiness.

This is a **development experiment**, not a production benchmark. The
allowlisted bundle contains 23 reviewed training cases and six reviewed
internal validation cases, each exported for Understanding and SupportReview
(46 and 12 task records respectively). All 29 cases were previously exposed
to development. Frozen evaluation v1 and v2 data are excluded. The canonical
500-case dataset and provisional references are never bundled.

Run `python -m qa.experimental_training --bundle` from the repository root
before upload. The command revalidates the source-lineage partition, current
human-final labels, export fingerprints, and exclusion flags. Record the
printed bundle SHA-256. Upload only `stage6_cloud_bundle.zip` to the chosen
authenticated Google Cloud project. The bundle includes pinned model
revisions, configuration, the cloud runner, schemas, and pinned Python
packages. Record the exact GPU image, driver, CUDA, Python, PyTorch, package
versions, zone, instance type, disk size, and bundle SHA in the run log.

## Cloud preflight and execution

Select a region/zone only after checking project quota, accelerator
availability, and current G2/A2 pricing. A single L4 24 GB G2 VM is the
initial 9B candidate; fail preflight if the maximum sequence length or model
does not fit. A separate A100 80 GB A2 Ultra VM is the 27B baseline
candidate. These are requested resources, not measured capacity claims. Apply
the project's budget alert and an external VM lifetime limit before starting.
Stop/delete the VM after artifacts are downloaded. The `max_runtime_minutes`
field is an operator limit, not an enforced timeout in the Python process.

On a Linux CUDA VM with a compatible driver, use an isolated Python 3.11
environment. Install PyTorch 2.8.0 from the official CUDA 12.8 wheel index,
then the bundle's pinned requirements. Verify the installed stack imports,
CUDA BF16 support, and model repository access before GPU work. Do not
continue if any dependency fails to resolve at the pinned version.

```bash
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install 'torch==2.8.0' --index-url https://download.pytorch.org/whl/cu128
python -m pip install -r requirements-cloud.txt
python cloud_run.py preflight --config run_config.json
python cloud_run.py train --config run_config.json --output runs/9b-adapter-v1
python cloud_run.py benchmark --config run_config.json --output runs/9b-base-v1
python cloud_run.py benchmark --config run_config.json --adapter runs/9b-adapter-v1/adapter --output runs/9b-tuned-v1
python cloud_run.py preflight --config baseline_27b.json
python cloud_run.py benchmark --config baseline_27b.json --output runs/27b-base-v1
```

Extract the zip into a fresh directory before these commands. `preflight`
loads only the tokenizer and rejects silent truncation. `train` loads the
9B model, performs one response-only QLoRA epoch, and writes an adapter plus
loss and hardware audit. Each benchmark generates against the **same six
internal validation cases** for each task. It records schema validity,
literal source-citation accuracy, SupportReview verdict agreement, generated
token count, and per-example inference latency. The baseline and adapter
benchmarks must use the same machine and dependency environment for a fair
latency comparison. Run the 27B baseline separately on its configured GPU.
Archive the configs, prediction files, metrics, adapter, training audit,
environment details, and cloud billing record as a versioned run artifact.

The generated `blind_claim_review.jsonl` needs independent human review to
count unsupported claims. Literal citation checks do not prove semantic
support, and schema compliance does not prove correctness. Keep the
unsupported-claim rate unset until that review. Do not use these
development-exposed cases to make a production promotion decision. Actual
GPU cost must come from the selected project's price and measured VM lifetime
or billing export; the bundle deliberately does not invent a cost estimate.
