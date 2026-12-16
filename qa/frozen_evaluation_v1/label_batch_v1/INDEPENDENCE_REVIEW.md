# Evaluation batch 1: independence decision record

This is an **internal coordinator artifact**. Do not give it, the batch
manifest, the risk audit, or repository access to blind reviewers. The only
reviewer-facing artifacts are `review_packet.md` and
`blank_worksheets.jsonl`, and their distribution is currently held.

## Scope and result

The frozen 500-case manifest and canonical dataset are unchanged. The 80
evaluation cases are 20 whole lineages; none shares a declared lineage with
112 development-exposed cases. All 500 source fingerprints are unique. Among
the 80 evaluation sources, there are no normalized exact duplicates, and
there are no normalized exact matches against development sources. These are
necessary checks, **not proof of semantic independence**.

All 80 evaluation IDs are listed exactly in `risk_audit.json` under
`shared_four_step_template_case_ids`. Every selected evaluation lineage uses
the synthetic `-01` title/tool, `-02` action, `-03` comparison, `-04`
counterexample/outcome scaffold. Development previously exposed all four
members of `hr-synthetic-v1-civil-beam-analysis-*`,
`hr-synthetic-v1-interdisciplinary-clinic-workflow-*`, and
`hr-synthetic-v1-research-peer-review-*`. Thus the response structure and
several judgment boundaries were visible in development. The common fixture
also leaves generator provenance unresolved. The batch is **not cleared as
independent**.

## Specific cross-split source risks

The lexical screen uses word TF-IDF cosine over source text with a 0.40
reporting threshold. It is a triage signal, not a semantic decision rule.
The following seven pairs crossed that threshold; each ID is exact.

| Evaluation case | Development-exposed case | Similarity | Interpretation |
| --- | --- | ---: | --- |
| `hr-synthetic-v1-semantic_traps-uncited-prestige-03` | `hr-synthetic-v1-research-peer-review-02` | 0.596 | Near-paraphrase of external peer review stated while personal contribution is unspecified. Critical answer-pattern leakage. |
| `hr-synthetic-v1-cybersecurity-threat-model-01` | `hr-stage4b-trap-third-party` | 0.574 | Same threat-model/security-controls topic; evaluation is a title-only case and development states third-party ownership. Strong topic/template exposure, not an identical conclusion. |
| `hr-synthetic-v1-mechanical-mesh-convergence-02` | `hr-stage4b-mech-mesh-validation` | 0.491 | Same bracket contacts/boundaries/strain scenario; evaluation omits the mesh comparison. Strong progression leakage. |
| `hr-synthetic-v1-electrical_embedded-fpga-logic-01` | `hr-stage4b-ee-verilog-bare` | 0.487 | Same bare Verilog/tool-only boundary. Strong judgment-pattern leakage. |
| `hr-synthetic-v1-mechanical-mesh-convergence-03` | `hr-stage4b-mech-mesh-validation` | 0.464 | Both describe bracket contact/boundary setup and mesh-convergence strain comparison to a load test. Critical semantic near-duplicate. |
| `hr-synthetic-v1-semantic_traps-uncited-prestige-02` | `hr-synthetic-v1-research-peer-review-01` | 0.422 | Publication with review process and personal contribution unspecified. Strong answer-pattern overlap. |
| `hr-synthetic-v1-mechanical-mesh-convergence-04` | `hr-stage4b-mech-mesh-validation` | 0.405 | Same bracket/mesh/load-test scene but ownership reversed to another engineer. Strong counterexample leakage. |

Manual reading also found related cases below the lexical threshold:
`hr-synthetic-v1-electrical_embedded-fpga-logic-02` and
`hr-electrical-embedded-design` both describe an authored Verilog counter;
`hr-synthetic-v1-research-preprint-code-01` and
`hr-stage4b-research-preprint-method` both use second-author preprint status,
with different contribution evidence. These are semantic-family risks, not
asserted duplicates. The screen cannot rule out other paraphrases or external
exposure.

Within evaluation, ten cross-lineage pairs exceed 0.60 normalized character
similarity (all IDs/scores in `risk_audit.json`). Examples are
`hr-synthetic-v1-interdisciplinary-agriculture-sensors-03` vs.
`hr-synthetic-v1-research-preprint-code-03` (0.712: wrote code and compared to
manually checked records) and
`hr-synthetic-v1-interdisciplinary-community-routing-04` vs.
`hr-synthetic-v1-semantic_traps-self-report-verification-04` (0.654: timed a
manual-versus-script task and claimed an improvement). Different nouns do not
make these independent evidence patterns.

## Frozen membership and recommended action

No evaluation case has been removed or replaced. The 20-case batch selects
one case from each of the 20 frozen evaluation lineages, two per domain, and
five from each `-01` through `-04` stratum. It includes three screened
cross-split cases:
`hr-synthetic-v1-cybersecurity-threat-model-01`,
`hr-synthetic-v1-mechanical-mesh-convergence-03`, and
`hr-synthetic-v1-semantic_traps-uncited-prestige-03`.

For an independence claim, prepare an explicitly versioned **evaluation v2**
with new, independently sourced lineages, particularly replacing the complete
`semantic_traps-uncited-prestige` and `mechanical-mesh-convergence` lineages.
The `cybersecurity-threat-model` and `electrical_embedded-fpga-logic` lineages
also need a decision because their development relatives expose the judgment
boundary. Replacing these with existing reserve siblings would not solve the
shared synthetic scaffold. A new generation/source process and provenance
review should address all 20 lineages before calling the split leakage-safe.
Version 1 remains frozen as historical evidence.

The owner must decide whether this prepared batch is (a) held until a v2
independent-source replacement is approved, or (b) distributed as an explicitly
**contaminated pilot** for reviewer-process testing only, excluded from any
unbiased model-performance claim. Even in a pilot, reviewers must be
independent of development and see only the blind packet/forms. No labels are
generated or imported here.

## Human-label and attestation boundary

The canonical dataset currently has **0/80** independent evaluation labels;
readiness remains false. `qa.human_review_dataset.validate_record` checks
source/fixture integrity, cited labels, taxonomy/rubric validity, final-review
status, reviewer, and timestamp. `qa.frozen_evaluation.readiness` also requires
all 80 final labels plus matching per-case `IndependentReview` attestations:
same reviewer and timestamp, post-freeze date, non-development reviewer,
matching final-label and frozen-manifest hashes, and true source-first,
answers-hidden, and independence assertions. The saved attestation list is
empty. A worksheet is an input to human adjudication, not a final-label import.

Before distribution, the owner must designate independent reviewers, approve
the rubric (still provisional), choose the held-vs-pilot/v2 path, define secure
packet-only access, and arrange manual adjudication/attestation and disagreement
resolution. Attestations document assertions; they cannot independently prove
that reviewers lacked earlier access.
