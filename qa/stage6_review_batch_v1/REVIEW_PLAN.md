# Stage 6 development review batch v1

The requesting user approved the existing `qualitative-v1` rubric and Stage 6
annotation procedures in this chat. The binding record is
`RUBRIC_APPROVAL_RECORD.json`; the approved reviewer-facing protocol is
`ANNOTATION_PROTOCOL_v1.md`. Claim splitting must never duplicate competency
credit from the same evidence. The rubric source file and its provisional
metadata remain unchanged to preserve the exact approved digest. Reviewer
assignments and adjudications are still pending.

## Scope and access

This is a **prepared, unreviewed development-data batch**. The coordinator-only
`selection.json` maps the 60 canonical IDs to blind IDs, source hashes, domains,
and lineages. Give reviewers only `review_packet.md`, an individual copy of the
matching blank worksheet from `blank_worksheets.jsonl`, and the approved rubric.
Neither the worksheet nor this batch changes a canonical label. Keep reviewers
away from the repository, provisional references, model predictions, previous
development reviews, and each other's submissions until both are sealed.

All 60 sources are synthetic repository fixtures. Fifty-four come from the
earlier varied QA cohort; six come from the four-step imported synthetic set.
They span 37 declared source lineages. This improves coverage of development
judgment boundaries, not representation of real applicants. The six imported
cases each come from a different lineage. Do not use this batch as an independent
model benchmark or treat source-lineage names alone as proof of semantic
independence.

Four selected cases share a lineage with the current internal validation slice:
`hr-stage4b-inter-digital-installation`, `hr-stage4b-inter-env-sensor`,
`hr-stage4b-inter-finance-workflow`, and
`hr-stage4b-trap-comparison-impact`. They are included for distinct source
contexts and boundary review, but cannot join training while those lineages
remain in validation. Adjudication does not decide their future split.

## Selection rationale

Six cases per domain cover civil, computer science, cybersecurity,
electrical/embedded, interdisciplinary, machine learning, mechanical, research,
semantic traps, and teaching. The source-first selection deliberately includes:

- Sparse titles, tool lists, and vague accomplishment verbs, where unknown
  must remain distinct from absence.
- Guided work, bounded individual contributions, team ownership, and explicit
  third-party work.
- Methods, comparisons, measured outcomes, reported outcomes, and proposed
  versus adopted work.
- Publication and peer-review claims, qualitative analysis, policy work, and
  methods outside the current competency taxonomy.

Examples of difficult boundaries include
`hr-stage4b-civil-load-number-trap` (a number without personal method),
`hr-stage4b-cs-architected-vague` (title-like verb),
`hr-stage4b-ee-team-pcb` (assembly versus design),
`hr-stage4b-mech-fabricated-not-designed` (fabrication versus design),
`hr-stage4b-research-preprint-method` (authorship and method versus peer review),
`hr-stage4b-trap-resume-silent` (missing versus absent), and
`hr-synthetic-v1-semantic_traps-adoption-vs-proposal-03` (comparison versus
adoption). These are coordinator notes, not reviewer hints.

## Rubric approval gate

The current `data/taxonomy/evaluation_rubric.yaml` is `provisional: true`, with
no validator or source. Before distributing worksheets, a named rubric owner
must answer and sign the eight questions in
`qa/evaluation_v2/RUBRIC_APPROVAL_QUESTIONS.md` against the exact rubric digest:

1. Shared versus led ownership, including what corroboration is required.
2. Designed versus investigated depth when both fit one claim.
3. Claimed versus verified external review, including preprints and unknown venues.
4. Reported versus measured versus adopted impact and evidence requirements.
5. Explicit absence, unknown, conflicting sources, and missing contribution.
6. Assignable competencies versus unmapped methods from summary text.
7. Exact citation handling for redactions, OCR, translation, and corrections.
8. Disagreement threshold, adjudicator authority, and escalation.

Record the approver, UTC time, rubric SHA-256, protocol version, and secure
approval reference. Do not fill approval fields from provisional answers.

## Review and adjudication procedure

1. The coordinator verifies `python -m qa.stage6_review_batch` and the source
   digests, appoints two reviewers per case, and checks that neither reviewer
   saw development answers. Distribute only blind source packets and separate
   blank worksheets after rubric approval.
2. Each reviewer reads the source first, records exact document quotes, claim
   attribution and presence, the four rubric dimensions with rationale,
   demonstrated competencies or unmapped methods, unsupported inferences,
   conflicts, and uncertainty. Leave unsupported fields unknown; do not infer
   from a title, tool name, prestige, or numeric result alone.
3. Seal both independent submissions before comparison. A third adjudicator
   resolves each field disagreement against exact source quotes and the
   approved rubric, records both original values and the reason for resolution,
   and requests source clarification when the source is insufficient.
4. Only after a human signs the resolved case should a separate, explicit
   import create a human-final label and a new versioned training partition.
   Recompute lineage-safe train/validation membership and export freshness.
   Keep all 80 frozen v1 evaluation cases excluded. Do not overwrite the
   existing 23/6 manifest or claim independent evaluation readiness.

Current human-final count is **29 before and after packet preparation**:
23 training, six internal validation. The 60 worksheets contain no judgments.
Even if every selected case is eventually approved, that is future human work,
not a current training-data count. Independent evaluation v2 still has zero
cases and requires its own approved collection process.
