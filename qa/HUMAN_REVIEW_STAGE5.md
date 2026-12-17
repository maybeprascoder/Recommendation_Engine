# Stage 5 independent human adjudication

Stage 5 turns the selected Stage 4C batch into a source-first manual-review
workflow. It is for human adjudication only. It does not run model diagnostics,
does not pre-fill `human_review.final_label`, and does not promote provisional
references or model predictions into gold labels.

Use:

```powershell
python -m qa.stage5_human_review
```

This refreshes:

- `qa/HUMAN_REVIEW_STAGE5_PACKET.md`
- `qa/human_review_stage5_forms.jsonl`

Use this validation before and after editing the selected manifest:

```powershell
python -m qa.human_review_batch
python -m qa.stage5_human_review --check
```

## Review protocol

For each case:

1. Read only the `Source text - read first` section.
2. Fill the independent adjudication worksheet from the source alone.
3. Record supported claims and unsupported claims separately.
4. For presence, choose `REPORTED_PRESENT`, `CONFIRMED_ABSENT`, or `UNKNOWN`.
   Use `CONFIRMED_ABSENT` only when the source explicitly says the applicant
   did not do the thing. Use `UNKNOWN` when the source is silent or ambiguous.
5. Record ownership, depth, evaluation, and impact only when the source supports
   the rubric label.
6. Record supported competencies only when the applicant demonstrates the skill.
   Bare tool names stay context-only.
7. Record disagreements, uncertainty, and reviewer notes before reading the
   provisional/model comparison sections.
8. Read provisional and model interpretation as comparison material only.
9. Fill `final_adjudicated_label` only after the independent review decision is
   complete.
10. Only then should a reviewer transfer the result into
    `human_review.final_label` in `qa/human_review_cases.jsonl`.

The selected batch stays pending until that last transfer is performed by a
human reviewer with a reviewer ID and timestamp.

## Priority

The packet orders selected cases so Stage 4D semantic edge cases appear first
when they are already in the 30-case batch. Other boundary cases are then
ordered ahead of straightforward positive examples, especially cases involving
bare tools, explicit absence, third-party attribution, metric/impact boundaries,
publication claims, and unsupported competency routing.
