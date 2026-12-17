# Independent evaluation v2 — empty intake, not a benchmark

Version 2 starts with **zero cases**. Its target is 20 independently collected,
consented, anonymized student evidence bundles. No source, provisional answer,
model output, or human-final label is seeded from v1. The 500-case canonical
dataset and frozen v1 manifest remain untouched. V1 is a development diagnostic
corpus and is the comparison baseline, not a source of v2 cases.

The executable contract is `qa/evaluation_v2.py` (`EvaluationCase`,
`EvidenceDocument`, `CollectionProvenance`, `SemanticClearance`,
`IndependentReview`, and `Adjudication`). JSON Schemas are exported beside this
file. Unknown fields are rejected. `manifest.json` records the 20-case target,
current case IDs, and hashes of the v1 manifest and provisional rubric. The
JSONL files are empty by design. `rubric_approval.json` and
`collection_approval.json` are `null` until named humans approve an exact
rubric/protocol and the actual source selection, respectively.

## Intake contract

Each case has an opaque `ev2-` ID and a separate opaque `B2-` reviewer ID,
one unique participant key and source-lineage key, domain tags, and one or more
source documents. Accepted document kinds are resume, academic project,
research description, internship, publication, and other student evidence.
There is no required wording or four-step progression. Every document records
the exact anonymized text and SHA-256 fingerprint, its evidence kind, a SHA-256
of the original artifact retained in a controlled store, a secure reference
to that original, and an extraction method. Original files and direct
identifiers should not be placed in this repository.

Provenance requires a real collection channel (student direct, institutional
partner, or consented archive), collector and collection time, consent record
reference with evaluation-only permission, participant/lineage keys,
anonymization and privacy checks, and a signed assertion that the source was
not reused from development. These attestations are evidence to audit; they
cannot alone prove independence. Collection, consent, privacy, and original
artifact records must be retained in the controlled source store.

`python -m qa.evaluation_v2 --candidate <secure-anonymized-cases.jsonl>`
screens a candidate file read-only; it prints only case IDs and overlap-hit
counts. The coordinator must then update `cases.jsonl` and `manifest.json`
through a reviewed intake change. The loader rejects duplicate case/blind IDs,
participant or lineage reuse, duplicate exact/normalized sources within v2 or
against all 500 existing examples, changed source fingerprints, and v1 baseline
drift. A lexical screen flags close source pairs for manual semantic review;
it does **not** certify semantic independence. A separate named reviewer must
consider all flagged IDs, record any additional conceptual or template overlap,
and sign a source-hash- and baseline-hash-bound clearance or exclusion. An
uncertain origin or unresolved overlap means exclusion or continued hold.

## Blind review and adjudication

The coordinator generates packet content with `render_blind_packet` only after
provenance and semantic screening. Share only the `B2-` IDs and anonymized
source text, plus `REVIEWER_WORKSHEET.md` and the approved rubric/protocol.
Never give reviewers the v2 mapping manifest, existing corpus, screening hits,
other reviewers' answers, model outputs, or secure originals. Each reviewer
records a source-first judgment with exact document quotes, ID, UTC time,
source/rubric hashes, and answers-hidden/development-independence attestations.
Two distinct independent reviewers are required for every case. They must not
be the collector.

A third human adjudicator compares their independently submitted labels only
after both are sealed. `adjudications.jsonl` must record the two reviewer IDs,
every disputed field path with both values, exact source quote, resolution and
rationale, plus a separately entered final label. An adjudicator cannot be a
reviewer or collector. Equal labels still require a documented adjudication.
The validator checks label citations against every source document. It never
copies a provisional, reviewer, or model answer into a final label.

Run `python -m qa.evaluation_v2` to validate the repository and print readiness.
Readiness requires exactly 20 valid independent sources; human rubric approval;
human signoff on the actual domain/evidence mix and documented gaps;
clear semantic reviews; two source-first, blind, independent labels per case;
and complete third-person adjudication with matching hashes. **Current status:
0/20 sources, no rubric approval, no reviews, no benchmark readiness.** No
inference or training path is included. Once collection starts, changes to
sources, approvals or membership need explicit version control and re-review;
do not silently rewrite reviewed cases.
