# Human rubric decision record — draft for sign-off

**Status:** superseded by the user's approval in this chat and the separate
Stage 6 approval record. The checkboxes below remain an archive of the
unapproved draft, not reviewer submissions.

- Rubric: `data/taxonomy/evaluation_rubric.yaml`, `qualitative-v1`
- Rubric SHA-256 (portable LF digest):
  `476f5d0d1d967ceb82295003769e7cc762177845c3d5fb9681a294e07107d6de`
- Current rubric state: `provisional: true`, `validated_by: null`, `source: null`
- Proposed annotation protocol: `stage6-calibration-v1-draft` (inactive)
- Approver ID: **[human to fill]**
- Approved at (UTC): **[human to fill]**
- Secure approval record reference: **[human to fill]**

For each item, mark **Approve** or write a correction. These are interpretations
for human review. They do not change the rubric file, code, labels, or scoring.
The case quotes below are source text, not answers. Give reviewers only the
blind pilot packet after approval, not this internal decision record.

## 1. Shared versus led ownership

- **Implemented policy:** `shared` requires an explicit individual contribution
  within collaborative work. `led` requires explicit direction or independent
  ownership; a title, possessive, or action verb alone is insufficient. Work
  attributed to someone else cannot give the applicant a positive judgment.
- **Ambiguous source:** `hr-stage4b-ee-team-pcb`: “Our team produced a sensor PCB
  and passed bring-up; I assembled the boards, while another teammate designed
  the schematic and layout.”
- **Recommended interpretation:** Attribute the stated assembly to the
  applicant and the design to the teammate. Record `led` only when the source
  explicitly describes the applicant directing or independently owning the
  relevant deliverable. An explicit self-report can support a *reported*
  ownership label; a second source is needed only to call it independently
  verified, not to record the report. Preserve uncertainty when wording cannot
  distinguish `shared` from `led`.
- **Guard:** Team success and a strong verb cannot become unsupported design,
  leadership, or adjacent competency credit.
- **Rule change?** No. This clarifies the boundary and verification status.
- **Human decision:** [ ] Approve  [ ] Correct: __________________________

## 2. Designed versus investigated depth

- **Implemented policy:** Each canonical claim has exactly one depth judgment.
  `designed` requires stated choices or adaptation to constraints;
  `investigated` requires an explicit question, method, and analysis. Neither
  label is a general rank above the other.
- **Ambiguous source:** `hr-synthetic-v1-teaching-lesson-rubric-03`: “I designed
  the writing lesson and rubric and compared scoring of sample essays with
  another tutor to identify ambiguous rubric wording.”
- **Recommended interpretation:** Split separable design and investigation
  activities into separately cited claims. If one indivisible claim contains
  both, choose the label for its primary explicitly described method, record
  the other method in the rationale, and flag unresolved ambiguity for
  adjudication. Never award two depth labels to one claim.
- **Guard:** A comparison or design word alone cannot inflate a claim into
  multiple methods or competencies.
- **Rule change?** No code/rubric change; this is a new annotation tie-break.
- **Human decision:** [ ] Approve  [ ] Correct: __________________________

## 3. Claimed versus verified external review

- **Implemented policy:** `externally_reviewed` means external assessment is
  explicitly stated **as a source claim**; it is unverified until corroborated.
  Publication status does not establish the applicant's contribution, and
  external review of a publication does not review a separate work claim.
- **Ambiguous source:** `hr-stage4b-research-preprint-method`: “I am second
  author on an arXiv preprint; I implemented the preprocessing pipeline and
  drafted the methods section.”
- **Recommended interpretation:** A preprint, journal name, conference abstract,
  venue reputation, or editorial formatting check does not by itself establish
  external peer review. Record `externally_reviewed` for the publication claim
  only when the supplied source explicitly states external assessment; mark it
  reported until independently verified. Attribute methods separately.
- **Guard:** Publication prestige cannot turn into research ownership, verified
  evaluation, or measured impact.
- **Rule change?** No. This applies the rubric's explicit-claim distinction.
- **Human decision:** [ ] Approve  [ ] Correct: __________________________

## 4. Reported, measured, and adopted impact

- **Implemented policy:** Impact requires a stated outcome. `reported` is a
  concrete outcome without a measurement method; `measured` requires an outcome
  plus method or comparison; `adopted` requires actual use by identified users
  or an organization. A bare number, comparison, or publication is context.
- **Ambiguous source:** `hr-synthetic-v1-semantic_traps-adoption-vs-proposal-03`:
  “I drafted the handoff checklist and compared it with the current form using
  five historical handoffs; no adoption or result is reported.”
- **Recommended interpretation:** This source supports a stated comparison,
  not an impact or adoption claim. For a source stating both measured outcome
  and actual adoption, make separate cited claims when distinct; otherwise
  record the primary supported outcome and preserve the other in the rationale.
  Do not infer usage from a proposal or numeric change without a method.
- **Guard:** Evaluation activity cannot automatically become applicant impact.
- **Rule change?** No code/rubric change; the mixed-outcome tie-break is a new
  annotation protocol detail.
- **Human decision:** [ ] Approve  [ ] Correct: __________________________

## 5. Absence, unknown, conflict, and unverifiable claims

- **Implemented policy:** The schema distinguishes `reported_present`,
  `reported_absent`, and `unknown`. Missing dimensions are completed as
  `unknown`; the scoring architecture never treats unknown as zero. Source
  claims remain reports unless separately verified.
- **Ambiguous source:** `hr-stage4b-trap-resume-silent`: “The submitted resume
  contains no information about cryptography.”
- **Recommended interpretation:** Silence about cryptography is `unknown`, not
  a report that the applicant lacks it. Use `reported_absent` only for an
  explicit negative source statement about the applicant. Preserve conflicting
  documents as separate cited claims, flag the conflict, and withhold a
  positive competency judgment until clarified. Missing contribution remains
  unknown even when a team outcome is described.
- **Guard:** No missing or contradictory text becomes a false deficit or an
  unsupported positive skill.
- **Rule change?** No. This clarifies the existing three-state contract.
- **Human decision:** [ ] Approve  [ ] Correct: __________________________

## 6. Competency credit from a short summary

- **Implemented policy:** A suggestion must identify a catalog competency or
  use a null ID for an observed unmapped method. Named tools are context only.
  Programming requires an explicit action and artifact; quantitative analysis
  requires an explicit method. Citation and support checks reject unrelated
  domain claims.
- **Ambiguous source:** `hr-stage4b-civil-load-number-trap`: “The beam reaction
  was 42 kN.”
- **Recommended interpretation:** Record the number as source context. Do not
  assign structural analysis or quantitative-analysis competency without an
  applicant action and relevant method. For an explicit method outside the
  taxonomy, preserve its exact observed wording with `competency_id: null`
  and request taxonomy review separately.
- **Guard:** Numbers, tools, topics, and neighboring skills cannot be promoted
  to demonstrated competencies.
- **Rule change?** No. This applies current support gates and taxonomy policy.
- **Human decision:** [ ] Approve  [ ] Correct: __________________________

## 7. Exact quotes and changing source text

- **Implemented policy:** Every citation must be a nonblank exact substring of
  its identified source document. The canonical source has a SHA-256 digest;
  changing its text invalidates the existing source binding.
- **Ambiguous source example:** If OCR of the pilot PCB source renders
  “sensor PCB” as “sensor P8B,” a reviewer cannot silently correct the quote
  while citing the uncorrected OCR text. This is an example of a possible source
  defect, not a change to the stored case.
- **Recommended interpretation:** Review a stable, approved anonymized text
  version and cite its exact words. Mark uncertain OCR, translation, or
  redaction as uncertain; consult the authorized original through the
  coordinator. A material correction requires a new source digest and
  re-review before adjudication. Never reconstruct an uncited passage.
- **Guard:** A plausible paraphrase or repaired OCR cannot supply evidence for
  a skill that the reviewed source does not actually state.
- **Rule change?** No validator change; this adds source-version procedure.
- **Human decision:** [ ] Approve  [ ] Correct: __________________________

## 8. Disagreement and adjudicator authority

- **Implemented policy:** Existing v2 review machinery enumerates differing
  JSON field paths and requires two independent reviews and a separate human
  adjudicator. The Stage 6 plan calls for resolving every disputed field with
  exact quotes and rationale; no Stage 6 worksheet auto-creates a final label.
- **Ambiguous source:** The PCB example can yield disagreement over the
  applicant's assembly contribution versus the teammate's design contribution.
- **Recommended interpretation:** Compare sealed reviews at the field level,
  including missing/extra claims, attribution, presence, each rubric dimension,
  competency ID, and citation. A third person records both values, the exact
  quote, resolution, and rationale. If both reviewers find an approved rule
  unusable, pause that field and ask the rubric owner for a signed protocol
  clarification; re-review affected cases under the same version or issue a
  new version. The adjudicator cannot overrule the rubric silently.
- **Guard:** A tie, majority vote, or provisional/model answer cannot become
  an unsupported human-final competency claim.
- **Rule change?** No scoring change; this specifies Stage 6 escalation.
- **Human decision:** [ ] Approve  [ ] Correct: __________________________

## Sign-off

All eight decisions must be resolved. If any correction changes rubric labels
or their meaning, revise and version the rubric/protocol, recompute its digest,
and reissue this record before review. Do not populate
`qa/evaluation_v2/rubric_approval.json` from this draft automatically.

- Final protocol version: **[human to fill]**
- Final rubric SHA-256: **[human to verify]**
- Human approver name/ID: **[human to fill]**
- UTC approval time: **[human to fill]**
- Secure signed record reference: **[human to fill]**
