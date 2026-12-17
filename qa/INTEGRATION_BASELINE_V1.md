# Integration baseline v1

Prepared from `codex/stage4d-qwen-diagnostics` at
`6f42634958fffe59c5bb89d83b04b03f426c57dd` for
`integration/engine-baseline-v1`. The remote main branch already contains this
base through merge commit `ca0de3db842caab01e55e562312cad18da943cf9`.
This integration does not merge main or authorize model training.

## Implementation scope

- Stage 5 source-first adjudication packets, validation and approved-label
  application; development replay/comparison and diagnostic receipts.
- Understanding normalization, attribution and evidence guards, paired prompt
  updates and regression tests. Scoring formulas and annotation protocols are
  unchanged by integration preparation.
- Expansion to 500 synthetic research cases, with 29 existing adjudicated cases;
  historical holdout and frozen evaluation v1, plus empty independent v2 intake
  schemas, approval templates, leakage checks and evaluation scripts.
- Stage 6 lineage-aware training candidate manifests, provenance, exports,
  configuration templates, review batches and annotation protocols.
- Experimental cloud runner, pinned dependency/configuration files, bundle
  validation and no-GPU regression tests. No training was initiated.

## Publication boundaries

**This public branch is an incomplete research baseline.** The user requested
that every file containing the existing named reviewer attribution remain
local. Consequently these new or updated files are not published:

- `qa/STAGE5_DEVELOPMENT_SET_REPORT.md`
- `qa/apply_stage5_approved.py`
- `qa/frozen_evaluation_v1/manifest.json`
- `qa/human_review_cases.jsonl` (the pre-existing committed version remains)
- `qa/human_review_stage5_forms.jsonl`
- `qa/training_dataset_v1/manifest.json`
- `qa/training_dataset_v1/provenance.jsonl`
- `tests/test_stage5_human_review.py`

Dependent Stage 5/6 validation cannot pass in a public checkout without an
authorized privacy-safe replacement dataset and consistent manifests. No
identities, labels, provenance hashes or tests were rewritten to conceal this
gap. Do not treat local validation with withheld files as validation of the
published snapshot. The implementation scope above describes the local work;
these exclusions narrow what this branch publishes.

Environment files, credentials, virtual environments, model weights,
checkpoints, generated cloud bundle, local student profiles and private review
directories are ignored. Synthetic datasets, evaluation scripts, annotation
protocols, blank worksheets and safe configurations are retained.

The Stage 6 parent and pilot `selection.json` files are coordinator-only and
remain local. Do not distribute the repository to answer-blind reviewers;
follow the existing reviewer handoff protocol.

The parent selection is reproducible from the complete synthetic corpus.
Once authorized research inputs are supplied, a coordinator must generate
this ignored local prerequisite before
running the existing artifact-consistency test (no model invocation):

```python
from qa.stage6_review_batch import OUTPUT, artifacts

path = OUTPUT / "selection.json"
with path.open("x", encoding="utf-8", newline="\n") as stream:
    stream.write(artifacts()["selection.json"])
```

This deliberately refuses to replace an existing selection. The pilot mapping
remains a locally retained coordinator artifact. Tests and protocols have not
been weakened to accommodate the publication exclusions.

## Validation

The complete local working-tree suite collected 815 tests and finished with
**810 passed, 2 failed, 3 errors**. The two failures are
`test_profile_followup_continues_latest_snapshot_and_saves_answer` (socket
timeout) and `test_interpretation_correction_confirmation_receipt_and_replay`
(HTTP 504 / CLI_TIMEOUT), both in `tests/test_review_http.py`. Three installed
distribution tests in `tests/test_packaging.py` error because the selected
environment has no `pip` module. Pytest also reports cache-permission warnings.
No tests were skipped or weakened. Ruff passes on both the working tree and
the public snapshot. Git's whitespace check reports two existing Markdown
hard-break lines in the annotation protocol; these are intentionally preserved.

The staged public snapshot was exported into a separate directory and its full
suite finished with **749 passed, 27 failed, 35 errors** (811 tests). Failures
cover missing frozen/training manifests, the older committed canonical dataset,
missing coordinator selections and dependent review/evaluation assertions.
The three missing-pip packaging errors recur. An additional editable-install
path assertion fails because this snapshot uses the existing environment tied
to the original checkout. This is not a clean-environment certification.
The two HTTP tests that failed in the original run pass in this second run;
the original timeout failures remain recorded above.

The excluded research inputs are a known blocker, not a passing baseline.
No test or failure was hidden to make the public snapshot appear complete.
The local `.venv` has a missing base interpreter. The existing
`.venv-stage6-gpu` Python 3.11.9 environment can run the suite; selecting that
interpreter does not start training.
