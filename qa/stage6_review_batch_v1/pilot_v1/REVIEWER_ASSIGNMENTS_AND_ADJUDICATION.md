# Calibration pilot: coordinator instructions

**Status:** rubric approved by the requesting user; reviewers not assigned or
dispatched. This is a development review pilot, not
independent evaluation. The coordinator keeps `selection.json` private. Give
reviewers only their assigned blind source sections from `review_packet.md`,
their matching blank worksheets, and the human-approved rubric/protocol.

## Assignment register

Use two distinct humans per case and a third human adjudicator. Fill actual
reviewer IDs only after checking conflicts and confirming that neither reviewer
has seen provisional labels, model outputs, earlier reviews, or the mapping.
Do not use an approver's signature as a substitute for a source review.

## First case handoff

Start with blind ID `S6R-ADA245B30B`. Its separate source-only file and two
blank, metadata-prefilled worksheets are in `first_case_handoff/`. The approval
draft used this case as an example and discussed its interpretation, so anyone
who saw that discussion, including the rubric approver, should coordinate
this case rather than submit one of its blind reviews.

1. Enter two actual, distinct, answer-blind human reviewer IDs in the register
   below; reserve a different human as adjudicator. Check access/conflicts.
2. Give each reviewer only `first_case_handoff/S6R-ADA245B30B_source.md`,
   `../ANNOTATION_PROTOCOL_v1.md`, the approved rubric, and their own separate
   `reviewer_A_blank.json` or `reviewer_B_blank.json`. Do not send the mapping,
   approval decision examples, or the other worksheet.
3. Each reviewer enters their own ID, actual UTC review time, attestations,
   source-cited judgments, and uncertainty, then submits independently to a
   controlled location. The coordinator seals both submissions.
4. Only after both are complete may the third human see them and record all
   field disagreements, source evidence, resolution, and rationale. Do not
   create a human-final label from a blank form or one review.

| Blind ID | Reviewer A ID | Reviewer B ID | Adjudicator ID | Status |
| --- | --- | --- | --- | --- |
| S6R-ADA245B30B | [assign] | [assign] | [assign] | held |
| S6R-AD59D4B2E5 | [assign] | [assign] | [assign] | held |
| S6R-E90E8E7B09 | [assign] | [assign] | [assign] | held |
| S6R-1986AD38B6 | [assign] | [assign] | [assign] | held |
| S6R-2E92EFFEFD | [assign] | [assign] | [assign] | held |
| S6R-5C687F2B0A | [assign] | [assign] | [assign] | held |
| S6R-C6AE8329A0 | [assign] | [assign] | [assign] | held |
| S6R-CAF836DBA4 | [assign] | [assign] | [assign] | held |
| S6R-4D0E59B663 | [assign] | [assign] | [assign] | held |
| S6R-42A7DDA192 | [assign] | [assign] | [assign] | held |

## Before dispatch

1. Verify `../RUBRIC_APPROVAL_RECORD.json` and distribute
   `../ANNOTATION_PROTOCOL_v1.md` with the approved rubric. Bind both to
   rubric SHA-256
   `476f5d0d1d967ceb82295003769e7cc762177845c3d5fb9681a294e07107d6de`.
   If wording or labels change, issue a new rubric/protocol digest and reissue
   this pilot. The rubric file itself is unchanged by the approval record.
2. Check `selection.json` against the parent 60-case selection, canonical
   source fingerprints, frozen evaluation manifest, and rubric digest. Confirm
   ten pending cases, ten domains, ten distinct lineages, and zero frozen cases.
3. Assign two reviewers independently to each blind ID. Prefer reviewers with
   the relevant domain literacy while rotating pairs across domains. Keep
   actual identities in a controlled register. A reviewer must not adjudicate
   that case; the adjudicator must not have prepared its source or its first
   two reviews.
4. Send each reviewer only their assigned source section and blank worksheet.
   Do not send this file, the internal selection, the 60-case packet, previous
   labels, provisional references, or model outputs. Avoid a shared editable
   worksheet. Set a UTC submission deadline and record the exact source and
   rubric hashes distributed.

## Independent review and calibration

1. Each reviewer reads the source first and records exact quotes, claim
   attribution and presence, the four rubric dimensions, competency or
   unmapped method suggestions, context-only terms, unsupported inferences,
   and uncertainty. Their source-first and answers-hidden attestations, human
   ID, UTC time, source hash, and rubric hash are required. Blank or uncertain
   evidence remains unknown; a worksheet does not create a label.
2. Seal both submissions before either reviewer sees the other. Reject or
   restart a review if its source/rubric hash differs, independence is doubtful,
   or required citations are missing. Do not use a model or provisional answer
   to repair it.
3. Compare the sealed reviews at each claim and field: missing or extra claims,
   exact quotes, attribution, presence, ownership, depth, evaluation, impact,
   competency ID, observed method, context, and support verdict. Record every
   discrepancy, not only differences that seem consequential. Check repeated
   descriptions and overlapping citations so claim splitting cannot duplicate
   competency credit for one demonstrated action or method.
4. A separate adjudicator records both reviewer values, the exact source
   passage, resolved value, and rationale for each disagreement. If the source
   cannot resolve it, retain unknown and request clarification. If both
   reviewers expose an unresolved *rubric* ambiguity, pause that field and
   return it to the rubric owner for a signed clarification or new version;
   re-review affected cases rather than silently changing their answers.
5. After adjudication, discuss recurring **rule boundaries** with reviewers
   using blind IDs and source evidence. Record any changed interpretation and
   identify all pilot cases needing re-review. Keep the two original reviews
   and adjudication trail; do not overwrite them with consensus notes.

## Gate before expanding to the remaining 50

The coordinator confirms ten complete independent pairs, ten separate human
adjudications, all citations bound to the distributed source, all eight rubric
decisions stable, and no unresolved field or reviewer-access conflict. Only
then distribute the remaining 50 as a separate wave under the same approved
protocol. If the rubric changes, version it and re-review affected pilot cases
first. Human-final import is a later explicit, signed operation; the present
training count remains 23 and internal validation remains six.
