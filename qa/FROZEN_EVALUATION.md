# Frozen evaluation v1 — October 16, 2026

Authoritative membership: `frozen_evaluation_v1/manifest.json`, paired with
`manifest.sha256`. The old `stage5_independent_evaluation_holdout.json` is retained
unchanged as historical evidence. Its 25 cases are previously exposed, not untouched.

| Membership | Cases | Recorded lineages | Canonical split |
| --- | ---: | ---: | --- |
| Reserved evaluation | 80 | 20 | test |
| Development-exposed, excluded | 112 | 37 | unassigned |
| Reserve | 308 | 77 | unassigned |
| Total | 500 | 134 | 80 test; 420 unassigned |

No training/validation membership is assigned. Development-exposed is an exclusion
classification, not approval to train on provisional labels. Selection reserves two
whole eligible lineages per domain (eight cases per domain), ordered by a salted
SHA-256 digest with the seed recorded in the manifest. It never ranks by answers
or agreement. Exposed groups are excluded before domain balancing.

## Exposure evidence and limits

The audit scans QA JSON artifacts (including manifests, failures, comparisons and
replays), local ignored `data/reviews` artifacts/reference exports, embedded model
predictions, existing adjudications, and case-specific references in QA/test/source
Python files. Matching uses case IDs, exact sources and fingerprints. Failed calls
count as exposure. Historical evidence survives removal of local ignored artifacts.

103 cases have direct evidence: all 100 original cases and three synthetic cases
used in targeted tests/correction code. Nine synthetic siblings are also excluded.
The full list is in `frozen_evaluation_v1/exposure_report.md`; evidence paths and
hashes are in the manifest. All 29 original final-review blocks are hash-protected.
The canonical edit changes only 80 split tokens, preserving sources, provisional
references, predictions and all human-review blocks.

No-recorded-exposure is not proof of untouched data. Selected cases are synthetic
and available in a shared fixture. Generic schema checks are not classified as
semantic calibration. External activity, generator contamination, and semantic
relatives recorded under different lineage names remain unknown. Independent
provenance/near-duplicate review is required before generalization claims.
The checksum prevents accidental drift, not malicious replacement of both files.

## Membership is not readiness

Evaluation is **NOT READY: 0/80 independently reviewed labels**. The 29 existing
final labels belong to development. Distribute only `review_packet.md` to reviewers,
with case-independent rubric instructions. It contains sources and blank worksheets,
not provisional/model/final answers or exposure hints. Reviewers must not consult
the answer fixtures or development packets. Distribution and independence require
human controls; sharing the whole repository would defeat answer blinding.

After source-first human adjudication, a human-controlled import must populate the
canonical review block. This tool does not import or promote labels. Record matching
entries in `independent_reviews.json` with:

- `review_id`, `reviewer_id`, `reviewed_at` matching the canonical review;
- `final_label_sha256`: `digest(final_label.model_dump(mode="json"))`;
- `manifest_sha256`: `digest(manifest.model_dump(mode="json"))` (canonical JSON
  digest, distinct from the portable file checksum);
- `source_first`, `answers_hidden`, `independent_of_development`: all true.

Use `qa.frozen_evaluation.digest`. Reviews must postdate freezing; recorded development
reviewers cannot adjudicate independent evaluation. All 80 cases need validated final
labels and matching attestations. A flag alone, missing attestations, stale hashes,
or partial coverage cannot enable readiness. Attestations record human assertions;
they do not prove independence or semantic correctness.

## Validation and safeguards

```powershell
.\.venv\Scripts\python.exe -W ignore -m qa.frozen_evaluation
.\.venv\Scripts\python.exe -W ignore -m qa.human_review_dataset
.\.venv\Scripts\python.exe -m pytest tests/test_frozen_evaluation.py -q
```

The evaluation command validates the frozen snapshot and rechecks current exposure;
it does not select new membership. `--freeze` refuses existing output. Changes require
an explicitly reviewed version/migration. The dataset loader enforces frozen content,
membership, labels and splits. Duplicate fingerprints are rejected even within one
partition. Tests cover whole-lineage reassignment, cross-split overlap, failed-call
exposure, source/label drift, and answer-free packet generation.

Source refresh and seed replacement are blocked after freezing. Canonical development
diagnostics exclude test/validation cases even with `all`; explicit reserved selections
fail. The cross-domain diagnostics/reference-export CLI rejects reserved sources before
provider creation. Direct library/external calls can bypass these guards. A separate
controlled post-adjudication evaluation runner is still needed; development diagnostics
on reserved sources invalidate their sealed status.

## Preservation and remaining work

Pre-existing dirty files and hashes were saved outside the repository under
`../.audit-backups/stage5-evaluation-20261016/`. Nothing was staged or committed.
No engine source/prompt changes, inference, fine-tuning, or label promotion occurred.

Remaining blockers: independent review of all 80 cases and their lineage provenance;
adjudication of a representative training pool; train/validation assignments; an
adjudicated-only training exporter; controlled evaluation execution; and existing
Stage 5 semantic/model reliability issues. Case 3 remains pending.

## Files changed by this implementation

Validation recorded on October 16, 2026: full pytest suite **776 passed** (274.27s);
targeted dataset/evaluation/review suite **49 passed**; Ruff passed; strict mypy
passed for 19 source files. Frozen evaluation validation, original Stage 5 packet
freshness and selected-batch validation passed. `git diff --check` passed with
line-ending notices only. Exact-byte comparison against the protected input confirms
only 80 canonical split-token replacements and no changes to any `src/` file.

New implementation, tests and documentation:

- `qa/frozen_evaluation.py`
- `tests/test_frozen_evaluation.py`
- `qa/FROZEN_EVALUATION.md`

New frozen artifacts:

- `qa/frozen_evaluation_v1/manifest.json`
- `qa/frozen_evaluation_v1/manifest.sha256`
- `qa/frozen_evaluation_v1/review_packet.md`
- `qa/frozen_evaluation_v1/exposure_report.md`
- `qa/frozen_evaluation_v1/independent_reviews.json`

Existing files updated, preserving their pre-task edits:

- `qa/human_review_cases.jsonl` — 80 split values only.
- `qa/human_review_dataset.py` — duplicate and frozen-snapshot validation; seed guard.
- `qa/run_human_review_diagnostics.py` — reserved-source exclusion.
- `qa/cross_domain_evidence.py` — reserved-source diagnostic/export guard.
- `qa/import_synthetic_provisional_cases.py` — frozen-data refresh guard.
- `qa/build_stage5_holdout.py` — historical exposure notice and generation guard.
- `tests/test_human_review_dataset.py` — explicit split-count assertions.
- `tests/test_human_review_diagnostics.py` — reserved cases excluded from selection.
- `tests/test_synthetic_provisional_import.py` — imported cases' new split counts.
