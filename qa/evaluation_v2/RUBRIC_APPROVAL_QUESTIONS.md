# Decisions required before blind labels

`data/taxonomy/evaluation_rubric.yaml` is `qualitative-v1`, marked
`provisional: true`, with `validated_by: null` and `source: null`. Its four
dimensions are ownership, depth, evaluation, and impact. A named human rubric
owner must resolve and sign these questions, publish the annotation protocol,
and bind approval to the exact rubric SHA-256 before reviewers begin:

1. What separates `shared` from `led` ownership in team work, internships,
   and coauthored research? Is a self-report sufficient, or must a second
   source corroborate independent ownership?
2. Can `designed` and `investigated` both describe one claim? If the schema
   allows only one depth label, what is the decision rule for mixed work?
3. Does `externally_reviewed` mean a source *claims* external review or that
   venue/reviewer evidence has been independently verified? How are preprints,
   conference abstracts, editorial checks, and unknown venues handled?
4. What separates `reported`, `measured`, and `adopted` impact when a resume
   supplies numbers without method, or adoption without usage evidence?
5. How are explicit absence, unknown, conflicting documents, unverifiable
   claims, and missing contribution details recorded without turning unknown
   into zero or assuming absence?
6. Which taxonomy competencies can human reviewers assign from a resume
   summary alone? How are unmapped methods preserved without inventing a node?
7. What is the rule for exact quotes from redacted documents, partial OCR,
   multilingual sources, and source corrections after initial review?
8. What discrepancy granularity triggers adjudication, and who can adjudicate
   a case when both independent reviewers disagree with the rubric owner?

The approval record must name the approver, UTC time, rubric hash, protocol
version, and secure approval reference. Do not fill it automatically or treat
existing provisional references as final labels.
