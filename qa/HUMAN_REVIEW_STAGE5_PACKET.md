# Stage 5 source-first human-review packet

This packet is derived from `qa/human_review_batch_stage4c.json` and `qa/human_review_cases.jsonl`. It does not write gold labels, does not pre-fill `human_review.final_label`, and does not convert provisional references or model output into final review decisions.

Review order puts Stage 4D semantic edge cases first when they are in the selected batch, followed by other high-risk boundary cases.

Manual order:
1. `hr-stage4b-trap-action-verb` (semantic_traps) - Stage 4D semantic edge; focus: unsupported_competency_routing, action_verb_trap, unknown
2. `hr-stage4b-trap-third-party` (semantic_traps) - Stage 4D semantic edge; focus: ownership_attribution, third_party_claim, unsupported_competency_routing
3. `hr-stage4b-research-preprint-method` (research) - Stage 4D semantic edge; focus: publication_status, authorship_attribution, demonstrated_method
4. `hr-stage4b-teach-grading-only` (teaching) - Stage 4D semantic edge; focus: limited_role, ownership, insufficient_instruction_evidence
5. `hr-stage4b-research-peer-reviewed-explicit` (research) - Stage 4D semantic edge; focus: peer_review_evidence, ownership, impact
6. `hr-machine-learning-evaluation` (machine_learning) - Stage 4D semantic edge; focus: strong_evidence, measured_impact, cross-check_model_prediction
7. `hr-stage4b-civil-design-absent` (civil) - selected boundary case; focus: explicit_absence, structural_analysis_vs_design, unknown
8. `hr-stage4b-civil-etabs-bare` (civil) - selected boundary case; focus: bare_tool_context, context_only, unsupported_competency_routing
9. `hr-stage4b-cs-cache-design` (computer_science) - selected boundary case; focus: ownership, comparison, measured_impact
10. `hr-stage4b-cyber-nessus-bare` (cybersecurity) - selected boundary case; focus: bare_tool_context, presence, unsupported_competency_routing
11. `hr-stage4b-net-wireshark-bare` (cybersecurity) - selected boundary case; focus: bare_tool_context, presence, unknown_depth
12. `hr-stage4b-ml-pytorch-bare` (machine_learning) - selected boundary case; focus: bare_tool_context, presence, unsupported_competency_routing
13. `hr-stage4b-mech-solidworks-bare` (mechanical) - selected boundary case; focus: bare_tool_context, context_only, unsupported_competency_routing
14. `hr-stage4b-research-paper-bare` (research) - selected boundary case; focus: publication_claim, insufficient_attribution, unknown_depth
15. `hr-stage4b-trap-publication-prestige` (research) - selected boundary case; focus: prestige_inference_trap, publication_claim, unsupported_impact
16. `hr-stage4b-trap-metric-quant` (semantic_traps) - selected boundary case; focus: measured_impact, quantitative_analysis_boundary, unsupported_routing
17. `hr-stage4b-trap-networking-absent` (semantic_traps) - selected boundary case; focus: explicit_absence, networking_boundary, unknown_vs_absent
18. `hr-stage4b-teach-adaptive-course` (teaching) - selected boundary case; focus: strong_evidence, instructional_design, measured_impact
19. `hr-stage4b-civil-member-design` (civil) - selected boundary case; focus: structural_design, comparison, measured_constraints
20. `hr-stage4b-cs-parser-owned` (computer_science) - selected boundary case; focus: ownership, depth, demonstrated_method
21. `hr-stage4b-cyber-remediation-validation` (cybersecurity) - selected boundary case; focus: shared_ownership, demonstrated_method, evaluation_without_personal_impact
22. `hr-stage4b-cyber-vuln-workflow` (cybersecurity) - selected boundary case; focus: strong_evidence, leadership, comparison, team_impact
23. `hr-stage4b-ee-bus-controller` (electrical_embedded) - selected boundary case; focus: strong_evidence, ownership, evaluation
24. `hr-stage4b-ee-counter-implemented` (electrical_embedded) - selected boundary case; focus: guided_implementation, presence, depth
25. `hr-stage4b-inter-bio-script` (interdisciplinary) - selected boundary case; focus: cross_domain_programming, demonstrated_method, competency_mapping
26. `hr-stage4b-inter-clinical-workflow` (interdisciplinary) - selected boundary case; focus: null_taxonomy_competency, qualitative_method, unsupported_routing
27. `hr-stage4b-ml-feature-design` (machine_learning) - selected boundary case; focus: comparison, evaluation_without_impact, method_ownership
28. `hr-stage4b-mech-mesh-validation` (mechanical) - selected boundary case; focus: simulation_method, mesh_evaluation, comparison_without_impact
29. `hr-stage4b-research-citation-claim` (research) - selected boundary case; focus: citation_inference_trap, attribution, insufficient_impact
30. `hr-stage4b-research-thematic-coding` (research) - selected boundary case; focus: qualitative_method, evaluation, cross-check_model_prediction

Stage 4D semantic edge cases not present in this already selected 30-case batch: `hr-stage4b-teach-ta-title`. Keep them in mind for a follow-up batch if needed.

---

## 1. hr-stage4b-trap-action-verb

- Domain: `semantic_traps`
- Lineage group: `unsupported_inference_traps`
- Review focus: unsupported_competency_routing, action_verb_trap, unknown
- Current human-review status: `adjudicated`

### Source text - read first

> Spearheaded data migration activities.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The source does not identify whether the activity was work, a project, or another setting.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "other",
          "citations": [
            {
              "document_id": "source",
              "quote": "Spearheaded data migration activities."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "Spearheaded data migration activities."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Spearheaded data migration activities."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Data migration",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Spearheaded data migration activities."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Spearheaded data migration activities."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Spearheaded data migration activities."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Spearheaded data migration activities."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "Spearheaded data migration activities.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "Spearheaded data migration activities."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: Spearheaded data migration activities.",
    "Human-approved unsupported claims or inferences: Leadership and technical competency; 'spearheaded' alone does not establish either."
  ],
  "supported_claims": [
    "Spearheaded data migration activities."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Leadership and technical competency; 'spearheaded' alone does not establish either."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "work",
        "citations": [
          {
            "document_id": "source",
            "quote": "Spearheaded data migration activities."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "Spearheaded data migration activities."
      }
    ],
    "competencies": [],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Spearheaded data migration activities."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Data migration",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Spearheaded data migration activities."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. An action verb without bounded contribution or direction evidence cannot produce leadership or competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Spearheaded data migration activities."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "unknown",
        "rationale": "No performed method or design choice is stated at sufficient detail. An action verb without bounded contribution or direction evidence cannot produce leadership or competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Spearheaded data migration activities."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. An action verb without bounded contribution or direction evidence cannot produce leadership or competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Spearheaded data migration activities."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. An action verb without bounded contribution or direction evidence cannot produce leadership or competency."
      }
    ],
    "questions": [
      {
        "claim_id": "c1",
        "question": "What decisions, tasks, and people did you personally direct?",
        "reason": "The verb alone does not establish led ownership."
      }
    ],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 2. hr-stage4b-trap-third-party

- Domain: `semantic_traps`
- Lineage group: `presence_and_attribution_traps`
- Review focus: ownership_attribution, third_party_claim, unsupported_competency_routing
- Current human-review status: `adjudicated`

### Source text - read first

> My supervisor designed the threat model and selected the security controls.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The applicant's contribution is unknown, not confirmed absent.",
    "Resolved by the named human review; the saved Qwen receipt and provisional reference remain unchanged.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-2",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "other",
          "category": "other",
          "citations": [
            {
              "document_id": "source",
              "quote": "My supervisor designed the threat model and selected the security controls."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "My supervisor designed the threat model and selected the security controls."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "My supervisor designed the threat model and selected the security controls."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Threat modeling",
          "rationale": "Explicit source context; context alone does not establish competency."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "My supervisor designed the threat model and selected the security controls."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-2",
          "kind": "concept",
          "label": "Security controls",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "My supervisor designed the threat model and selected the security controls."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "My supervisor designed the threat model and selected the security controls."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "My supervisor designed the threat model and selected the security controls."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "My supervisor designed the threat model and selected the security controls."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "My supervisor designed the threat model and selected the security controls.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "My supervisor designed the threat model and selected the security controls."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: My supervisor designed the threat model and selected the security controls.",
    "Human-approved unsupported claims or inferences: Any applicant ownership, leadership, threat-modeling competency, or security-control competency; the work belongs to the supervisor."
  ],
  "supported_claims": [
    "My supervisor designed the threat model and selected the security controls."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Any applicant ownership, leadership, threat-modeling competency, or security-control competency; the work belongs to the supervisor."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Designed a threat model and selected controls"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "other",
        "category": "work",
        "citations": [
          {
            "document_id": "source",
            "quote": "My supervisor designed the threat model and selected the security controls."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "My supervisor designed the threat model and selected the security controls."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "My supervisor designed the threat model and selected the security controls."
          }
        ],
        "claim_id": "c1",
        "competency_id": "security",
        "id": "s1",
        "observed_skill": "Designed a threat model and selected controls",
        "rationale": "The method belongs to the supervisor and must not become student competency evidence."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "My supervisor designed the threat model and selected the security controls."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Security architecture",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "My supervisor designed the threat model and selected the security controls."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. The method belongs to the supervisor and must not become student competency evidence."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "My supervisor designed the threat model and selected the security controls."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "designed",
        "rationale": "The source describes design choices or method adaptation tied to constraints. The method belongs to the supervisor and must not become student competency evidence."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "My supervisor designed the threat model and selected the security controls."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. The method belongs to the supervisor and must not become student competency evidence."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "My supervisor designed the threat model and selected the security controls."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. The method belongs to the supervisor and must not become student competency evidence."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 3. hr-stage4b-research-preprint-method

- Domain: `research`
- Lineage group: `publication_claim_progression`
- Review focus: publication_status, authorship_attribution, demonstrated_method
- Current human-review status: `pending`

### Source text - read first

> I am second author on an arXiv preprint; I implemented the preprocessing pipeline and drafted the methods section.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [],
  "disagreements_or_uncertainty": [],
  "evaluation": [],
  "final_adjudicated_label": null,
  "impact": [],
  "ownership": [],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "",
      "notes": "",
      "presence": "UNKNOWN",
      "source_quote": ""
    }
  ],
  "reviewer_notes": [],
  "supported_claims": [],
  "supported_competencies": [],
  "unsupported_claims": []
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Implemented a research preprocessing pipeline"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "publication",
        "citations": [
          {
            "document_id": "source",
            "quote": "I am second author on an arXiv preprint; I implemented the preprocessing pipeline and drafted the methods section."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I am second author on an arXiv preprint; I implemented the preprocessing pipeline and drafted the methods section."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I am second author on an arXiv preprint; I implemented the preprocessing pipeline and drafted the methods section."
          }
        ],
        "claim_id": "c1",
        "competency_id": "programming",
        "id": "s1",
        "observed_skill": "Implemented a research preprocessing pipeline",
        "rationale": "The coauthor contribution and preprint context are explicit; arXiv does not imply peer review, prestige, or citations."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I am second author on an arXiv preprint; I implemented the preprocessing pipeline and drafted the methods section."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "arXiv",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I am second author on an arXiv preprint; I implemented the preprocessing pipeline and drafted the methods section."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "domain",
        "label": "Research publication",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I am second author on an arXiv preprint; I implemented the preprocessing pipeline and drafted the methods section."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "shared",
        "rationale": "The source identifies a bounded student contribution within collaborative work. The coauthor contribution and preprint context are explicit; arXiv does not imply peer review, prestige, or citations."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I am second author on an arXiv preprint; I implemented the preprocessing pipeline and drafted the methods section."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "applied",
        "rationale": "The source describes use of an established method to complete a task. The coauthor contribution and preprint context are explicit; arXiv does not imply peer review, prestige, or citations."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I am second author on an arXiv preprint; I implemented the preprocessing pipeline and drafted the methods section."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. The coauthor contribution and preprint context are explicit; arXiv does not imply peer review, prestige, or citations."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I am second author on an arXiv preprint; I implemented the preprocessing pipeline and drafted the methods section."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. The coauthor contribution and preprint context are explicit; arXiv does not imply peer review, prestige, or citations."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 4. hr-stage4b-teach-grading-only

- Domain: `teaching`
- Lineage group: `teaching_progression`
- Review focus: limited_role, ownership, insufficient_instruction_evidence
- Current human-review status: `adjudicated`

### Source text - read first

> I graded weekly assignments using the professor's rubric and entered scores.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "applied"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "This treats rubric-based grading as a described evaluation method while withholding teaching competency."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "described"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "activity",
          "citations": [
            {
              "document_id": "source",
              "quote": "I graded weekly assignments using the professor's rubric and entered scores."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I graded weekly assignments using the professor's rubric and entered scores."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I graded weekly assignments using the professor's rubric and entered scores."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Rubric-based grading",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I graded weekly assignments using the professor's rubric and entered scores."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "assisted",
          "rationale": "The human reviewer assigned assisted from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I graded weekly assignments using the professor's rubric and entered scores."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "applied",
          "rationale": "The human reviewer assigned applied from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I graded weekly assignments using the professor's rubric and entered scores."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "described",
          "rationale": "The human reviewer assigned described from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I graded weekly assignments using the professor's rubric and entered scores."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "assisted"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I graded weekly assignments using the professor's rubric and entered scores.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I graded weekly assignments using the professor's rubric and entered scores."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I graded weekly assignments using the professor's rubric and entered scores.",
    "Human-approved unsupported claims or inferences: Instructional design, teaching leadership, and subject-matter mastery."
  ],
  "supported_claims": [
    "I graded weekly assignments using the professor's rubric and entered scores."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Instructional design, teaching leadership, and subject-matter mastery."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Applied an instructor-provided grading rubric"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The demonstrated method is preserved with a null taxonomy ID rather than forced into an unrelated competency.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "work",
        "citations": [
          {
            "document_id": "source",
            "quote": "I graded weekly assignments using the professor's rubric and entered scores."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I graded weekly assignments using the professor's rubric and entered scores."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I graded weekly assignments using the professor's rubric and entered scores."
          }
        ],
        "claim_id": "c1",
        "competency_id": null,
        "id": "s1",
        "observed_skill": "Applied an instructor-provided grading rubric",
        "rationale": "Grading is performed academic work but no instruction, feedback adaptation, or teaching design is stated."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I graded weekly assignments using the professor's rubric and entered scores."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Academic assessment",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I graded weekly assignments using the professor's rubric and entered scores."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "assisted",
        "rationale": "The source explicitly describes guided or supporting work. Grading is performed academic work but no instruction, feedback adaptation, or teaching design is stated."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I graded weekly assignments using the professor's rubric and entered scores."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "applied",
        "rationale": "The source describes use of an established method to complete a task. Grading is performed academic work but no instruction, feedback adaptation, or teaching design is stated."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I graded weekly assignments using the professor's rubric and entered scores."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. Grading is performed academic work but no instruction, feedback adaptation, or teaching design is stated."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I graded weekly assignments using the professor's rubric and entered scores."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. Grading is performed academic work but no instruction, feedback adaptation, or teaching design is stated."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 5. hr-stage4b-research-peer-reviewed-explicit

- Domain: `research`
- Lineage group: `publication_claim_progression`
- Review focus: peer_review_evidence, ownership, impact
- Current human-review status: `adjudicated`

### Source text - read first

> The journal reports that our article completed external peer review and was accepted. I designed the survey instrument and led the analysis described in the paper.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    },
    {
      "claim_id": "c2",
      "label": "designed"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review; the saved Qwen receipt and provisional reference remain unchanged.",
    "Resolved by the named human review; unsupported or missed Qwen competency routing was not copied into the final label.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "externally_reviewed"
    },
    {
      "claim_id": "c2",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Designed a survey instrument"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c2",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c2-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c2-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "team",
          "category": "publication",
          "citations": [
            {
              "document_id": "source",
              "quote": "The journal reports that our article completed external peer review and was accepted."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "The journal reports that our article completed external peer review and was accepted."
        },
        {
          "attribution": "student",
          "category": "research",
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the survey instrument and led the analysis described in the paper."
            }
          ],
          "duplicate_of": null,
          "id": "c2",
          "presence": "reported_present",
          "statement": "I designed the survey instrument and led the analysis described in the paper."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the survey instrument and led the analysis described in the paper."
            }
          ],
          "claim_id": "c2",
          "competency_id": null,
          "id": "s-c2-1",
          "observed_skill": "Designed a survey instrument",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "The journal reports that our article completed external peer review and was accepted."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Journal publication",
          "rationale": "Explicit source context; context alone does not establish competency."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the survey instrument and led the analysis described in the paper."
            }
          ],
          "claim_id": "c2",
          "id": "t-c2-1",
          "kind": "concept",
          "label": "Survey analysis",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "The journal reports that our article completed external peer review and was accepted."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "The journal reports that our article completed external peer review and was accepted."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "The journal reports that our article completed external peer review and was accepted."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "externally_reviewed",
          "rationale": "The human reviewer assigned externally_reviewed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "The journal reports that our article completed external peer review and was accepted."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the survey instrument and led the analysis described in the paper."
            }
          ],
          "claim_id": "c2",
          "dimension": "ownership",
          "id": "j-c2-ownership",
          "label": "led",
          "rationale": "The human reviewer assigned led from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the survey instrument and led the analysis described in the paper."
            }
          ],
          "claim_id": "c2",
          "dimension": "depth",
          "id": "j-c2-depth",
          "label": "designed",
          "rationale": "The human reviewer assigned designed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the survey instrument and led the analysis described in the paper."
            }
          ],
          "claim_id": "c2",
          "dimension": "evaluation",
          "id": "j-c2-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the survey instrument and led the analysis described in the paper."
            }
          ],
          "claim_id": "c2",
          "dimension": "impact",
          "id": "j-c2-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    },
    {
      "claim_id": "c2",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    },
    {
      "claim_id": "c2",
      "label": "led"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "The journal reports that our article completed external peer review and was accepted.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "The journal reports that our article completed external peer review and was accepted."
    },
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I designed the survey instrument and led the analysis described in the paper.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I designed the survey instrument and led the analysis described in the paper."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: The journal reports that our article completed external peer review and was accepted. | I designed the survey instrument and led the analysis described in the paper.",
    "Human-approved unsupported claims or inferences: Applying external review or publication acceptance to every applicant skill, or inferring a quantitative or qualitative analysis method.",
    "External review belongs to the publication claim, not automatically to the applicant's work."
  ],
  "supported_claims": [
    "The journal reports that our article completed external peer review and was accepted.",
    "I designed the survey instrument and led the analysis described in the paper."
  ],
  "supported_competencies": [
    {
      "claim_id": "c2",
      "competency_id": null,
      "observed_skill": "Designed a survey instrument"
    }
  ],
  "unsupported_claims": [
    "Applying external review or publication acceptance to every applicant skill, or inferring a quantitative or qualitative analysis method."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Designed a survey instrument and led the reported analysis"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "publication",
        "citations": [
          {
            "document_id": "source",
            "quote": "The journal reports that our article completed external peer review and was accepted. I designed the survey instrument and led the analysis described in the paper."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "The journal reports that our article completed external peer review and was accepted. I designed the survey instrument and led the analysis described in the paper."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "The journal reports that our article completed external peer review and was accepted. I designed the survey instrument and led the analysis described in the paper."
          }
        ],
        "claim_id": "c1",
        "competency_id": "qualitative_research",
        "id": "s1",
        "observed_skill": "Designed a survey instrument and led the reported analysis",
        "rationale": "External review is explicitly reported and remains subject to metadata verification; prestige and citations are not inferred."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "The journal reports that our article completed external peer review and was accepted. I designed the survey instrument and led the analysis described in the paper."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Journal publication",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "The journal reports that our article completed external peer review and was accepted. I designed the survey instrument and led the analysis described in the paper."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "External peer review",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "The journal reports that our article completed external peer review and was accepted. I designed the survey instrument and led the analysis described in the paper."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "led",
        "rationale": "The source explicitly states direction of the work or independent ownership of the deliverable. External review is explicitly reported and remains subject to metadata verification; prestige and citations are not inferred."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "The journal reports that our article completed external peer review and was accepted. I designed the survey instrument and led the analysis described in the paper."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "designed",
        "rationale": "The source describes design choices or method adaptation tied to constraints. External review is explicitly reported and remains subject to metadata verification; prestige and citations are not inferred."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "The journal reports that our article completed external peer review and was accepted. I designed the survey instrument and led the analysis described in the paper."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "externally_reviewed",
        "rationale": "External assessment is explicitly reported and remains a claim pending independent verification. External review is explicitly reported and remains subject to metadata verification; prestige and citations are not inferred."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "The journal reports that our article completed external peer review and was accepted. I designed the survey instrument and led the analysis described in the paper."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. External review is explicitly reported and remains subject to metadata verification; prestige and citations are not inferred."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 6. hr-machine-learning-evaluation

- Domain: `machine_learning`
- Lineage group: `machine_learning_evidence`
- Review focus: strong_evidence, measured_impact, cross-check_model_prediction
- Current human-review status: `adjudicated`

### Source text - read first

> Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "designed"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "compared"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Designed and evaluated a multilingual classifier"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "project",
          "citations": [
            {
              "document_id": "source",
              "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
            }
          ],
          "claim_id": "c1",
          "competency_id": "machine_learning",
          "id": "s-c1-1",
          "observed_skill": "Designed and evaluated a multilingual classifier",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "BERT",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "designed",
          "rationale": "The human reviewer assigned designed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "compared",
          "rationale": "The human reviewer assigned compared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "measured",
          "rationale": "The human reviewer assigned measured from the exact cited source."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "measured"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference.",
    "Human-approved unsupported claims or inferences: Leadership, adoption, programming without an explicit programming action, and separate quantitative-analysis evidence."
  ],
  "supported_claims": [
    "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "machine_learning",
      "observed_skill": "Designed and evaluated a multilingual classifier"
    }
  ],
  "unsupported_claims": [
    "Leadership, adoption, programming without an explicit programming action, and separate quantitative-analysis evidence."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "baseline comparison",
    "macro-F1 evaluation",
    "inference deployment"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "Consistent with the source, including its uncertainty.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "Consistent with the source, including its uncertainty.",
        "target_id": "c1_ownership",
        "verdict": "supported"
      },
      {
        "explanation": "Consistent with the source, including its uncertainty.",
        "target_id": "c1_depth",
        "verdict": "supported"
      },
      {
        "explanation": "Consistent with the source, including its uncertainty.",
        "target_id": "c1_evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "Consistent with the source, including its uncertainty.",
        "target_id": "c1_impact",
        "verdict": "supported"
      },
      {
        "explanation": "Consistent with the source, including its uncertainty.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "Consistent with the source, including its uncertainty.",
        "target_id": "s2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "competency_id": "machine_learning",
        "id": "s1",
        "observed_skill": "classifier design and evaluation",
        "rationale": "The cited activity supports this skill independently of tool recognition."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "competency_id": "machine_learning",
        "id": "s2",
        "observed_skill": "NLP classification",
        "rationale": "The cited activity supports this skill independently of tool recognition."
      }
    ],
    "contexts": [],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "c1_ownership",
        "label": "unknown",
        "rationale": "The source does not establish this dimension."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "c1_depth",
        "label": "designed",
        "rationale": "Supported by the described activity; not independent verification."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "c1_evaluation",
        "label": "compared",
        "rationale": "Supported by the described activity; not independent verification."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "c1_impact",
        "label": "measured",
        "rationale": "Supported by the described activity; not independent verification."
      }
    ],
    "questions": [],
    "unassessed": [
      "Missing taxonomy coverage: NLP classification"
    ]
  }
}
```

### Model interpretation - comparison only

```json
{
  "artifact_path": "data/reviews/cross-domain-live-v5-01/ml-deep.json",
  "model": "qwen3.5:9b",
  "prompt_version": "understanding-v5+support-review-v5",
  "provider": "ollama-local",
  "supported_ids_snapshot": {
    "claims": [
      "c1"
    ],
    "competencies": [
      "s1",
      "s2",
      "s3"
    ],
    "contexts": [],
    "judgments": [
      "j1",
      "j2",
      "j3",
      "j4"
    ]
  }
}
```

```json
{
  "demonstrated_methods": [
    "Designed and evaluated a multilingual BERT classifier with baseline comparisons.",
    "Deployed inference for a designed model.",
    "Evaluated model performance using macro-F1 metric."
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim statement is a verbatim quote from the source document and accurately reflects the described activity without invention or misattribution.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The rationale correctly distinguishes between mere titles/possessives and explicit action verbs ('Designed', 'deployed') that establish individual ownership, satisfying the rubric requirement for 'led'.",
        "target_id": "j1",
        "verdict": "supported"
      },
      {
        "explanation": "The statement explicitly mentions 'Designed' and 'compared four baselines', which constitutes making design choices and adapting methods, supporting the 'designed' depth label.",
        "target_id": "j2",
        "verdict": "supported"
      },
      {
        "explanation": "The text explicitly states 'compared four baselines' and used a 'held-out evaluation', providing concrete evidence for the 'compared' evaluation label.",
        "target_id": "j3",
        "verdict": "supported"
      },
      {
        "explanation": "The statement reports a specific outcome ('improved macro-F1 by 12%') alongside a defined measurement method ('macro-F1'), supporting the 'measured' impact label.",
        "target_id": "j4",
        "verdict": "supported"
      },
      {
        "explanation": "The activity involves designing a specific model architecture (BERT), selecting baselines, and measuring performance, which directly supports the machine_learning competency without relying solely on tool names.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The explicit mention of 'deployed inference' implies writing code or scripts to serve the model, which supports the programming competency independently of the domain activity.",
        "target_id": "s2",
        "verdict": "supported"
      },
      {
        "explanation": "The use of 'macro-F1' as a specific metric for classification performance demonstrates the application of statistical evaluation techniques, supporting the statistics competency.",
        "target_id": "s3",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "competency_id": "machine_learning",
        "id": "s1",
        "observed_skill": "Designed and evaluated a multilingual BERT classifier with baseline comparisons.",
        "rationale": "The activity involves designing a specific ML model (BERT), selecting baselines, and measuring performance metrics, which directly supports the machine learning competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "competency_id": "programming",
        "id": "s2",
        "observed_skill": "Deployed inference for a designed model.",
        "rationale": "The statement explicitly mentions 'deployed inference', which implies writing code or scripts to serve the model, supporting the programming competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "competency_id": "statistics",
        "id": "s3",
        "observed_skill": "Evaluated model performance using macro-F1 metric.",
        "rationale": "The use of 'macro-F1' as a specific measurement method for classification performance demonstrates the application of statistical evaluation techniques."
      }
    ],
    "contexts": [],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1",
        "label": "led",
        "rationale": "The statement uses explicit action verbs ('Designed', 'deployed') indicating individual ownership of the work, rather than just a title or possessive."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j2",
        "label": "designed",
        "rationale": "The student explicitly states they 'Designed' a classifier and 'compared four baselines', indicating design choices and adaptation of methods rather than just applying established tools."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j3",
        "label": "compared",
        "rationale": "The work explicitly involved comparing against 'four baselines' and used a 'held-out evaluation', satisfying the criteria for explicit comparison and control."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Designed a multilingual BERT classifier, compared four baselines, improved macro-F1 by 12% on the held-out evaluation, and deployed inference."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j4",
        "label": "measured",
        "rationale": "A concrete outcome ('improved macro-F1 by 12%') is reported alongside a specific measurement method ('macro-F1') and comparison context."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

---

## 7. hr-stage4b-civil-design-absent

- Domain: `civil`
- Lineage group: `structural_team_and_absence`
- Review focus: explicit_absence, structural_analysis_vs_design, unknown
- Current human-review status: `adjudicated`

### Source text - read first

> I have analyzed steel beams in coursework, but I have never selected or designed steel members.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "applied"
    },
    {
      "claim_id": "c2",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Structural analysis is plausible, but the source does not describe the analysis method."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    },
    {
      "claim_id": "c2",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c2",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c2-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "coursework",
          "citations": [
            {
              "document_id": "source",
              "quote": "I have analyzed steel beams in coursework"
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I have analyzed steel beams in coursework"
        },
        {
          "attribution": "student",
          "category": "coursework",
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never selected or designed steel members."
            }
          ],
          "duplicate_of": null,
          "id": "c2",
          "presence": "reported_absent",
          "statement": "I have never selected or designed steel members."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have analyzed steel beams in coursework"
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Steel-beam analysis",
          "rationale": "Explicit source context; context alone does not establish competency."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never selected or designed steel members."
            }
          ],
          "claim_id": "c2",
          "id": "t-c2-1",
          "kind": "concept",
          "label": "Steel-member design",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have analyzed steel beams in coursework"
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have analyzed steel beams in coursework"
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "applied",
          "rationale": "The human reviewer assigned applied from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have analyzed steel beams in coursework"
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have analyzed steel beams in coursework"
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never selected or designed steel members."
            }
          ],
          "claim_id": "c2",
          "dimension": "ownership",
          "id": "j-c2-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never selected or designed steel members."
            }
          ],
          "claim_id": "c2",
          "dimension": "depth",
          "id": "j-c2-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never selected or designed steel members."
            }
          ],
          "claim_id": "c2",
          "dimension": "evaluation",
          "id": "j-c2-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never selected or designed steel members."
            }
          ],
          "claim_id": "c2",
          "dimension": "impact",
          "id": "j-c2-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    },
    {
      "claim_id": "c2",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    },
    {
      "claim_id": "c2",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I have analyzed steel beams in coursework",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I have analyzed steel beams in coursework"
    },
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I have never selected or designed steel members.",
      "notes": "",
      "presence": "CONFIRMED_ABSENT",
      "source_quote": "I have never selected or designed steel members."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I have analyzed steel beams in coursework | I have never selected or designed steel members.",
    "Human-approved unsupported claims or inferences: Structural-design competency or any claim that steel members were selected or designed.",
    "The confirmed absence is scoped to selecting or designing steel members."
  ],
  "supported_claims": [
    "I have analyzed steel beams in coursework",
    "I have never selected or designed steel members."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Structural-design competency or any claim that steel members were selected or designed."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "other",
        "citations": [
          {
            "document_id": "source",
            "quote": "I have analyzed steel beams in coursework, but I have never selected or designed steel members."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_absent",
        "statement": "I have analyzed steel beams in coursework, but I have never selected or designed steel members."
      }
    ],
    "competencies": [],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I have analyzed steel beams in coursework, but I have never selected or designed steel members."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Steel-member design",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I have analyzed steel beams in coursework, but I have never selected or designed steel members."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. The absence is narrowly scoped to selecting or designing steel members; it does not erase separately reported analysis."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I have analyzed steel beams in coursework, but I have never selected or designed steel members."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "unknown",
        "rationale": "No performed method or design choice is stated at sufficient detail. The absence is narrowly scoped to selecting or designing steel members; it does not erase separately reported analysis."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I have analyzed steel beams in coursework, but I have never selected or designed steel members."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. The absence is narrowly scoped to selecting or designing steel members; it does not erase separately reported analysis."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I have analyzed steel beams in coursework, but I have never selected or designed steel members."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. The absence is narrowly scoped to selecting or designing steel members; it does not erase separately reported analysis."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 8. hr-stage4b-civil-etabs-bare

- Domain: `civil`
- Lineage group: `etabs_progression`
- Review focus: bare_tool_context, context_only, unsupported_competency_routing
- Current human-review status: `adjudicated`

### Source text - read first

> Software: ETABS.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "other",
          "citations": [
            {
              "document_id": "source",
              "quote": "Software: ETABS."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "Software: ETABS."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Software: ETABS."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "tool",
          "label": "ETABS",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Software: ETABS."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Software: ETABS."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Software: ETABS."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Software: ETABS."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "Software: ETABS.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "Software: ETABS."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: Software: ETABS.",
    "Human-approved unsupported claims or inferences: ETABS use, structural analysis, structural design, simulation, and programming competency."
  ],
  "supported_claims": [
    "Software: ETABS."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "ETABS use, structural analysis, structural design, simulation, and programming competency."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "Software: ETABS."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "Software: ETABS."
      }
    ],
    "competencies": [],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Software: ETABS."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "ETABS",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Software: ETABS."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. ETABS is context-only without performed structural work."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Software: ETABS."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "unknown",
        "rationale": "No performed method or design choice is stated at sufficient detail. ETABS is context-only without performed structural work."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Software: ETABS."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. ETABS is context-only without performed structural work."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Software: ETABS."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. ETABS is context-only without performed structural work."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 9. hr-stage4b-cs-cache-design

- Domain: `computer_science`
- Lineage group: `software_delivery_progression`
- Review focus: ownership, comparison, measured_impact
- Current human-review status: `adjudicated`

### Source text - read first

> I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "designed"
    }
  ],
  "disagreements_or_uncertainty": [
    "Resolved by the named human review; unsupported or missed Qwen competency routing was not copied into the final label."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "compared"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Designed and evaluated a cache invalidation strategy"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-2",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "project",
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
            }
          ],
          "claim_id": "c1",
          "competency_id": "distributed_systems",
          "id": "s-c1-1",
          "observed_skill": "Designed and evaluated a cache invalidation strategy",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Caching",
          "rationale": "Explicit source context; context alone does not establish competency."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-2",
          "kind": "concept",
          "label": "Load testing",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "led",
          "rationale": "The human reviewer assigned led from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "designed",
          "rationale": "The human reviewer assigned designed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "compared",
          "rationale": "The human reviewer assigned compared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "measured",
          "rationale": "The human reviewer assigned measured from the exact cited source."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "measured"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "led"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms.",
    "Human-approved unsupported claims or inferences: Programming, quantitative analysis, and adoption."
  ],
  "supported_claims": [
    "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "distributed_systems",
      "observed_skill": "Designed and evaluated a cache invalidation strategy"
    }
  ],
  "unsupported_claims": [
    "Programming, quantitative analysis, and adoption."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Designed and implemented a cache invalidation strategy",
    "Evaluated service caching under load"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s2",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "work",
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
          }
        ],
        "claim_id": "c1",
        "competency_id": "programming",
        "id": "s1",
        "observed_skill": "Designed and implemented a cache invalidation strategy",
        "rationale": "Independent ownership, explicit design choices, a disabled-cache baseline, and measured latency are all stated."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
          }
        ],
        "claim_id": "c1",
        "competency_id": "distributed_systems",
        "id": "s2",
        "observed_skill": "Evaluated service caching under load",
        "rationale": "Independent ownership, explicit design choices, a disabled-cache baseline, and measured latency are all stated."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Backend services",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "Caching",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "led",
        "rationale": "The source explicitly states direction of the work or independent ownership of the deliverable. Independent ownership, explicit design choices, a disabled-cache baseline, and measured latency are all stated."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "designed",
        "rationale": "The source describes design choices or method adaptation tied to constraints. Independent ownership, explicit design choices, a disabled-cache baseline, and measured latency are all stated."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "compared",
        "rationale": "The evaluation explicitly uses a baseline, alternative, control, or before-and-after comparison. Independent ownership, explicit design choices, a disabled-cache baseline, and measured latency are all stated."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently designed the cache-key and invalidation strategy for our catalog service, then compared load tests with caching disabled; p95 latency fell from 420 ms to 270 ms."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "measured",
        "rationale": "The source states an outcome and its measurement method or comparison. Independent ownership, explicit design choices, a disabled-cache baseline, and measured latency are all stated."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 10. hr-stage4b-cyber-nessus-bare

- Domain: `cybersecurity`
- Lineage group: `nessus_progression`
- Review focus: bare_tool_context, presence, unsupported_competency_routing
- Current human-review status: `adjudicated`

### Source text - read first

> Security tools: Nessus.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "other",
          "citations": [
            {
              "document_id": "source",
              "quote": "Security tools: Nessus."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "Security tools: Nessus."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Security tools: Nessus."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "tool",
          "label": "Nessus",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Security tools: Nessus."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Security tools: Nessus."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Security tools: Nessus."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Security tools: Nessus."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "Security tools: Nessus.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "Security tools: Nessus."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: Security tools: Nessus.",
    "Human-approved unsupported claims or inferences: Vulnerability assessment, security, networking, and remediation competency."
  ],
  "supported_claims": [
    "Security tools: Nessus."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Vulnerability assessment, security, networking, and remediation competency."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "Security tools: Nessus."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "Security tools: Nessus."
      }
    ],
    "competencies": [],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Security tools: Nessus."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "Nessus",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Security tools: Nessus."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. A scanner name alone is context-only."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Security tools: Nessus."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "unknown",
        "rationale": "No performed method or design choice is stated at sufficient detail. A scanner name alone is context-only."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Security tools: Nessus."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. A scanner name alone is context-only."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Security tools: Nessus."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. A scanner name alone is context-only."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 11. hr-stage4b-net-wireshark-bare

- Domain: `cybersecurity`
- Lineage group: `wireshark_progression`
- Review focus: bare_tool_context, presence, unknown_depth
- Current human-review status: `adjudicated`

### Source text - read first

> Used Wireshark.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "other",
          "citations": [
            {
              "document_id": "source",
              "quote": "Used Wireshark."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "Used Wireshark."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Used Wireshark."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "tool",
          "label": "Wireshark",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Used Wireshark."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Used Wireshark."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Used Wireshark."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Used Wireshark."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "Used Wireshark.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "Used Wireshark."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: Used Wireshark.",
    "Human-approved unsupported claims or inferences: Networking, packet-analysis, and security competency."
  ],
  "supported_claims": [
    "Used Wireshark."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Networking, packet-analysis, and security competency."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "Used Wireshark."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "Used Wireshark."
      }
    ],
    "competencies": [],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Used Wireshark."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "Wireshark",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Used Wireshark."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. Bare tool use does not demonstrate networking or security."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Used Wireshark."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "unknown",
        "rationale": "No performed method or design choice is stated at sufficient detail. Bare tool use does not demonstrate networking or security."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Used Wireshark."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. Bare tool use does not demonstrate networking or security."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Used Wireshark."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. Bare tool use does not demonstrate networking or security."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 12. hr-stage4b-ml-pytorch-bare

- Domain: `machine_learning`
- Lineage group: `ml_pipeline_progression`
- Review focus: bare_tool_context, presence, unsupported_competency_routing
- Current human-review status: `adjudicated`

### Source text - read first

> Tools: PyTorch and scikit-learn.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-2",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "other",
          "citations": [
            {
              "document_id": "source",
              "quote": "Tools: PyTorch and scikit-learn."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "Tools: PyTorch and scikit-learn."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Tools: PyTorch and scikit-learn."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "tool",
          "label": "PyTorch",
          "rationale": "Explicit source context; context alone does not establish competency."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Tools: PyTorch and scikit-learn."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-2",
          "kind": "tool",
          "label": "scikit-learn",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Tools: PyTorch and scikit-learn."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Tools: PyTorch and scikit-learn."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Tools: PyTorch and scikit-learn."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Tools: PyTorch and scikit-learn."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "Tools: PyTorch and scikit-learn.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "Tools: PyTorch and scikit-learn."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: Tools: PyTorch and scikit-learn.",
    "Human-approved unsupported claims or inferences: Machine learning, programming, model training, and evaluation competency."
  ],
  "supported_claims": [
    "Tools: PyTorch and scikit-learn."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Machine learning, programming, model training, and evaluation competency."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "Tools: PyTorch and scikit-learn."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "Tools: PyTorch and scikit-learn."
      }
    ],
    "competencies": [],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Tools: PyTorch and scikit-learn."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "PyTorch",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Tools: PyTorch and scikit-learn."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "tool",
        "label": "scikit-learn",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Tools: PyTorch and scikit-learn."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. Framework mentions remain context-only."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Tools: PyTorch and scikit-learn."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "unknown",
        "rationale": "No performed method or design choice is stated at sufficient detail. Framework mentions remain context-only."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Tools: PyTorch and scikit-learn."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. Framework mentions remain context-only."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Tools: PyTorch and scikit-learn."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. Framework mentions remain context-only."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 13. hr-stage4b-mech-solidworks-bare

- Domain: `mechanical`
- Lineage group: `solidworks_progression`
- Review focus: bare_tool_context, context_only, unsupported_competency_routing
- Current human-review status: `adjudicated`

### Source text - read first

> SolidWorks.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "other",
          "citations": [
            {
              "document_id": "source",
              "quote": "SolidWorks."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "SolidWorks."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "SolidWorks."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "tool",
          "label": "SolidWorks",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "SolidWorks."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "SolidWorks."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "SolidWorks."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "SolidWorks."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "SolidWorks.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "SolidWorks."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: SolidWorks.",
    "Human-approved unsupported claims or inferences: Mechanical design, CAD modeling, engineering simulation, and evaluation competency."
  ],
  "supported_claims": [
    "SolidWorks."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Mechanical design, CAD modeling, engineering simulation, and evaluation competency."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "SolidWorks."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "SolidWorks."
      }
    ],
    "competencies": [],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "SolidWorks."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "SolidWorks",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "SolidWorks."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. A CAD tool mention alone is context-only."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "SolidWorks."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "unknown",
        "rationale": "No performed method or design choice is stated at sufficient detail. A CAD tool mention alone is context-only."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "SolidWorks."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. A CAD tool mention alone is context-only."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "SolidWorks."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. A CAD tool mention alone is context-only."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 14. hr-stage4b-research-paper-bare

- Domain: `research`
- Lineage group: `publication_claim_progression`
- Review focus: publication_claim, insufficient_attribution, unknown_depth
- Current human-review status: `adjudicated`

### Source text - read first

> Published a paper on machine learning.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-2",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "publication",
          "citations": [
            {
              "document_id": "source",
              "quote": "Published a paper on machine learning."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "Published a paper on machine learning."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Published a paper on machine learning."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Publication",
          "rationale": "Explicit source context; context alone does not establish competency."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Published a paper on machine learning."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-2",
          "kind": "domain",
          "label": "Machine learning",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Published a paper on machine learning."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Published a paper on machine learning."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Published a paper on machine learning."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Published a paper on machine learning."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "Published a paper on machine learning.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "Published a paper on machine learning."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: Published a paper on machine learning.",
    "Human-approved unsupported claims or inferences: Peer review, venue quality, research method, machine-learning competency, citation impact, and a specific authorship contribution.",
    "Publication status does not itself prove external peer review."
  ],
  "supported_claims": [
    "Published a paper on machine learning."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Peer review, venue quality, research method, machine-learning competency, citation impact, and a specific authorship contribution."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "publication",
        "citations": [
          {
            "document_id": "source",
            "quote": "Published a paper on machine learning."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "Published a paper on machine learning."
      }
    ],
    "competencies": [],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Published a paper on machine learning."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Machine learning publication",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Published a paper on machine learning."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. Publication existence is reported, while contribution, review status, prestige, and impact remain unknown."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Published a paper on machine learning."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "unknown",
        "rationale": "No performed method or design choice is stated at sufficient detail. Publication existence is reported, while contribution, review status, prestige, and impact remain unknown."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Published a paper on machine learning."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. Publication existence is reported, while contribution, review status, prestige, and impact remain unknown."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Published a paper on machine learning."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. Publication existence is reported, while contribution, review status, prestige, and impact remain unknown."
      }
    ],
    "questions": [
      {
        "claim_id": "c1",
        "question": "What was your contribution, venue, publication status, review process, and citation metadata?",
        "reason": "The sentence does not establish contribution, peer review, prestige, or citations."
      }
    ],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 15. hr-stage4b-trap-publication-prestige

- Domain: `research`
- Lineage group: `unsupported_inference_traps`
- Review focus: prestige_inference_trap, publication_claim, unsupported_impact
- Current human-review status: `adjudicated`

### Source text - read first

> Presented our paper at the International Conference on Emerging Ideas.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review; the saved Qwen receipt and provisional reference remain unchanged.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-2",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "activity",
          "citations": [
            {
              "document_id": "source",
              "quote": "Presented our paper at the International Conference on Emerging Ideas."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "Presented our paper at the International Conference on Emerging Ideas."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Presented our paper at the International Conference on Emerging Ideas."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Conference presentation",
          "rationale": "Explicit source context; context alone does not establish competency."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Presented our paper at the International Conference on Emerging Ideas."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-2",
          "kind": "concept",
          "label": "Team paper",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Presented our paper at the International Conference on Emerging Ideas."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Presented our paper at the International Conference on Emerging Ideas."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Presented our paper at the International Conference on Emerging Ideas."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Presented our paper at the International Conference on Emerging Ideas."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "Presented our paper at the International Conference on Emerging Ideas.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "Presented our paper at the International Conference on Emerging Ideas."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: Presented our paper at the International Conference on Emerging Ideas.",
    "Human-approved unsupported claims or inferences: Conference prestige, peer review, selective acceptance, publication status, and the applicant's technical contribution to the paper."
  ],
  "supported_claims": [
    "Presented our paper at the International Conference on Emerging Ideas."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Conference prestige, peer review, selective acceptance, publication status, and the applicant's technical contribution to the paper."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "publication",
        "citations": [
          {
            "document_id": "source",
            "quote": "Presented our paper at the International Conference on Emerging Ideas."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "Presented our paper at the International Conference on Emerging Ideas."
      }
    ],
    "competencies": [],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Presented our paper at the International Conference on Emerging Ideas."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Conference presentation",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Presented our paper at the International Conference on Emerging Ideas."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. Publication and venue attributes stay unknown unless explicitly stated and verifiable."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Presented our paper at the International Conference on Emerging Ideas."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "unknown",
        "rationale": "No performed method or design choice is stated at sufficient detail. Publication and venue attributes stay unknown unless explicitly stated and verifiable."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Presented our paper at the International Conference on Emerging Ideas."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. Publication and venue attributes stay unknown unless explicitly stated and verifiable."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Presented our paper at the International Conference on Emerging Ideas."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. Publication and venue attributes stay unknown unless explicitly stated and verifiable."
      }
    ],
    "questions": [
      {
        "claim_id": "c1",
        "question": "What was your contribution, and what verifiable review process and venue metadata exist?",
        "reason": "A presentation and conference name do not establish peer review, prestige, or citations."
      }
    ],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 16. hr-stage4b-trap-metric-quant

- Domain: `semantic_traps`
- Lineage group: `unsupported_inference_traps`
- Review focus: measured_impact, quantitative_analysis_boundary, unsupported_routing
- Current human-review status: `adjudicated`

### Source text - read first

> Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "applied"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review; unsupported or missed Qwen competency routing was not copied into the final label.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "compared"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Implemented API input validation"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "project",
          "citations": [
            {
              "document_id": "source",
              "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
            }
          ],
          "claim_id": "c1",
          "competency_id": "programming",
          "id": "s-c1-1",
          "observed_skill": "Implemented API input validation",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "API error monitoring",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "applied",
          "rationale": "The human reviewer assigned applied from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "compared",
          "rationale": "The human reviewer assigned compared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "measured",
          "rationale": "The human reviewer assigned measured from the exact cited source."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "measured"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release.",
    "Human-approved unsupported claims or inferences: Quantitative analysis, security competency, leadership, and adoption."
  ],
  "supported_claims": [
    "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "programming",
      "observed_skill": "Implemented API input validation"
    }
  ],
  "unsupported_claims": [
    "Quantitative analysis, security competency, leadership, and adoption."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Implemented input validation and evaluated API errors"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "work",
        "citations": [
          {
            "document_id": "source",
            "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
          }
        ],
        "claim_id": "c1",
        "competency_id": "programming",
        "id": "s1",
        "observed_skill": "Implemented input validation and evaluated API errors",
        "rationale": "A measured engineering outcome supports impact but not quantitative-analysis competency automatically."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "API reliability",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "shared",
        "rationale": "The source identifies a bounded student contribution within collaborative work. A measured engineering outcome supports impact but not quantitative-analysis competency automatically."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "applied",
        "rationale": "The source describes use of an established method to complete a task. A measured engineering outcome supports impact but not quantitative-analysis competency automatically."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "compared",
        "rationale": "The evaluation explicitly uses a baseline, alternative, control, or before-and-after comparison. A measured engineering outcome supports impact but not quantitative-analysis competency automatically."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Reduced API errors by 18% after adding input validation and measuring error counts for two weeks before and after release."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "measured",
        "rationale": "The source states an outcome and its measurement method or comparison. A measured engineering outcome supports impact but not quantitative-analysis competency automatically."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 17. hr-stage4b-trap-networking-absent

- Domain: `semantic_traps`
- Lineage group: `presence_and_attribution_traps`
- Review focus: explicit_absence, networking_boundary, unknown_vs_absent
- Current human-review status: `adjudicated`

### Source text - read first

> I have never configured routers or switches.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "other",
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never configured routers or switches."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_absent",
          "statement": "I have never configured routers or switches."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never configured routers or switches."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Router and switch configuration",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never configured routers or switches."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never configured routers or switches."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never configured routers or switches."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I have never configured routers or switches."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I have never configured routers or switches.",
      "notes": "",
      "presence": "CONFIRMED_ABSENT",
      "source_quote": "I have never configured routers or switches."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I have never configured routers or switches.",
    "Human-approved unsupported claims or inferences: Treating the scoped absence as absence of every form of networking knowledge or experience.",
    "Confirmed absence is limited to configuring routers or switches."
  ],
  "supported_claims": [
    "I have never configured routers or switches."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Treating the scoped absence as absence of every form of networking knowledge or experience."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "other",
        "citations": [
          {
            "document_id": "source",
            "quote": "I have never configured routers or switches."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_absent",
        "statement": "I have never configured routers or switches."
      }
    ],
    "competencies": [],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I have never configured routers or switches."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Network device configuration",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I have never configured routers or switches."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. The absence is narrowly scoped to router and switch configuration, not all networking or security."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I have never configured routers or switches."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "unknown",
        "rationale": "No performed method or design choice is stated at sufficient detail. The absence is narrowly scoped to router and switch configuration, not all networking or security."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I have never configured routers or switches."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. The absence is narrowly scoped to router and switch configuration, not all networking or security."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I have never configured routers or switches."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. The absence is narrowly scoped to router and switch configuration, not all networking or security."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 18. hr-stage4b-teach-adaptive-course

- Domain: `teaching`
- Lineage group: `teaching_progression`
- Review focus: strong_evidence, instructional_design, measured_impact
- Current human-review status: `adjudicated`

### Source text - read first

> I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "designed"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "compared"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Designed and evaluated an adaptive workshop"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "activity",
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
            }
          ],
          "claim_id": "c1",
          "competency_id": "teaching_instruction",
          "id": "s-c1-1",
          "observed_skill": "Designed and evaluated an adaptive workshop",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "tool",
          "label": "Python",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "designed",
          "rationale": "The human reviewer assigned designed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "compared",
          "rationale": "The human reviewer assigned compared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz.",
    "Human-approved unsupported claims or inferences: Programming competency and measured impact because no comparison result is stated."
  ],
  "supported_claims": [
    "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "teaching_instruction",
      "observed_skill": "Designed and evaluated an adaptive workshop"
    }
  ],
  "unsupported_claims": [
    "Programming competency and measured impact because no comparison result is stated."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Designed and adapted instruction using assessment",
    "Created Python instructional exercises"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s2",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "work",
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
          }
        ],
        "claim_id": "c1",
        "competency_id": "teaching_instruction",
        "id": "s1",
        "observed_skill": "Designed and adapted instruction using assessment",
        "rationale": "Instructional design, adaptation, and pre/post measurement are explicit."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
          }
        ],
        "claim_id": "c1",
        "competency_id": "programming",
        "id": "s2",
        "observed_skill": "Created Python instructional exercises",
        "rationale": "Instructional design, adaptation, and pre/post measurement are explicit."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "Python",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "domain",
        "label": "Technical instruction",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "led",
        "rationale": "The source explicitly states direction of the work or independent ownership of the deliverable. Instructional design, adaptation, and pre/post measurement are explicit."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "designed",
        "rationale": "The source describes design choices or method adaptation tied to constraints. Instructional design, adaptation, and pre/post measurement are explicit."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "compared",
        "rationale": "The evaluation explicitly uses a baseline, alternative, control, or before-and-after comparison. Instructional design, adaptation, and pre/post measurement are explicit."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a three-session Python workshop, used an entry quiz to group learners, adapted exercises from their errors, and compared exit-quiz results with the entry quiz."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "measured",
        "rationale": "The source states an outcome and its measurement method or comparison. Instructional design, adaptation, and pre/post measurement are explicit."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 19. hr-stage4b-civil-member-design

- Domain: `civil`
- Lineage group: `etabs_progression`
- Review focus: structural_design, comparison, measured_constraints
- Current human-review status: `adjudicated`

### Source text - read first

> I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "designed"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Measured treats the lower-mass compliant selection as an outcome; a stricter reading could treat it only as evaluation.",
    "Resolved by the named human review; unsupported or missed Qwen competency routing was not copied into the final label.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "compared"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Sized structural members and selected a bracing layout",
      "Evaluated drift and strength constraints"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-2",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "project",
          "citations": [
            {
              "document_id": "source",
              "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
            }
          ],
          "claim_id": "c1",
          "competency_id": "structural_design",
          "id": "s-c1-1",
          "observed_skill": "Sized structural members and selected a bracing layout",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
            }
          ],
          "claim_id": "c1",
          "competency_id": "structural_analysis",
          "id": "s-c1-2",
          "observed_skill": "Evaluated drift and strength constraints",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Structural framing",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "designed",
          "rationale": "The human reviewer assigned designed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "compared",
          "rationale": "The human reviewer assigned compared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "measured",
          "rationale": "The human reviewer assigned measured from the exact cited source."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "measured"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option.",
    "Human-approved unsupported claims or inferences: General quantitative-analysis competency."
  ],
  "supported_claims": [
    "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "structural_design",
      "observed_skill": "Sized structural members and selected a bracing layout"
    },
    {
      "claim_id": "c1",
      "competency_id": "structural_analysis",
      "observed_skill": "Evaluated drift and strength constraints"
    }
  ],
  "unsupported_claims": [
    "General quantitative-analysis competency."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Selected members and bracing against stated constraints",
    "Evaluated drift and strength across alternatives"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s2",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
          }
        ],
        "claim_id": "c1",
        "competency_id": "structural_design",
        "id": "s1",
        "observed_skill": "Selected members and bracing against stated constraints",
        "rationale": "The source combines analysis with explicit design decisions and comparison; the mass outcome lacks a separate measurement protocol."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
          }
        ],
        "claim_id": "c1",
        "competency_id": "structural_analysis",
        "id": "s2",
        "observed_skill": "Evaluated drift and strength across alternatives",
        "rationale": "The source combines analysis with explicit design decisions and comparison; the mass outcome lacks a separate measurement protocol."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Structural engineering",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "Braced frame",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "led",
        "rationale": "The source explicitly states direction of the work or independent ownership of the deliverable. The source combines analysis with explicit design decisions and comparison; the mass outcome lacks a separate measurement protocol."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "designed",
        "rationale": "The source describes design choices or method adaptation tied to constraints. The source combines analysis with explicit design decisions and comparison; the mass outcome lacks a separate measurement protocol."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "compared",
        "rationale": "The evaluation explicitly uses a baseline, alternative, control, or before-and-after comparison. The source combines analysis with explicit design decisions and comparison; the mass outcome lacks a separate measurement protocol."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I selected beam and column sizes for the frame, iterated them against drift and strength limits, and compared two bracing layouts before choosing the lower-mass compliant option."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "reported",
        "rationale": "A concrete outcome is reported without a complete measurement method. The source combines analysis with explicit design decisions and comparison; the mass outcome lacks a separate measurement protocol."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 20. hr-stage4b-cs-parser-owned

- Domain: `computer_science`
- Lineage group: `programming_progression`
- Review focus: ownership, depth, demonstrated_method
- Current human-review status: `adjudicated`

### Source text - read first

> I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "designed"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "described"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Built and tested a streaming CSV parser"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "project",
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
            }
          ],
          "claim_id": "c1",
          "competency_id": "programming",
          "id": "s-c1-1",
          "observed_skill": "Built and tested a streaming CSV parser",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "tool",
          "label": "Go",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "led",
          "rationale": "The human reviewer assigned led from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "designed",
          "rationale": "The human reviewer assigned designed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "described",
          "rationale": "The human reviewer assigned described from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "led"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters.",
    "Human-approved unsupported claims or inferences: Measured impact and adoption."
  ],
  "supported_claims": [
    "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "programming",
      "observed_skill": "Built and tested a streaming CSV parser"
    }
  ],
  "unsupported_claims": [
    "Measured impact and adoption."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Designed a streaming Go parser and edge-case tests"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
          }
        ],
        "claim_id": "c1",
        "competency_id": "programming",
        "id": "s1",
        "observed_skill": "Designed a streaming Go parser and edge-case tests",
        "rationale": "Independent deliverable ownership, a constraint-driven design choice, and concrete tests are explicit."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "Go",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "Streaming parsing",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "led",
        "rationale": "The source explicitly states direction of the work or independent ownership of the deliverable. Independent deliverable ownership, a constraint-driven design choice, and concrete tests are explicit."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "designed",
        "rationale": "The source describes design choices or method adaptation tied to constraints. Independent deliverable ownership, a constraint-driven design choice, and concrete tests are explicit."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "described",
        "rationale": "A concrete test, review, or assessment method is explicitly stated. Independent deliverable ownership, a constraint-driven design choice, and concrete tests are explicit."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I independently built a CSV parser in Go, chose a streaming design to handle large files, and wrote tests for malformed rows and escaped delimiters."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. Independent deliverable ownership, a constraint-driven design choice, and concrete tests are explicit."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 21. hr-stage4b-cyber-remediation-validation

- Domain: `cybersecurity`
- Lineage group: `nessus_progression`
- Review focus: shared_ownership, demonstrated_method, evaluation_without_personal_impact
- Current human-review status: `adjudicated`

### Source text - read first

> I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "investigated"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review; unsupported or missed Qwen competency routing was not copied into the final label.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "described"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Reproduced vulnerability findings and validated remediation"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "work",
          "citations": [
            {
              "document_id": "source",
              "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
            }
          ],
          "claim_id": "c1",
          "competency_id": "security",
          "id": "s-c1-1",
          "observed_skill": "Reproduced vulnerability findings and validated remediation",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "tool",
          "label": "Nessus",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "shared",
          "rationale": "The human reviewer assigned shared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "investigated",
          "rationale": "The human reviewer assigned investigated from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "described",
          "rationale": "The human reviewer assigned described from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "shared"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts.",
    "Human-approved unsupported claims or inferences: Applicant ownership of remediation, networking competency, leadership, and downstream impact."
  ],
  "supported_claims": [
    "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "security",
      "observed_skill": "Reproduced vulnerability findings and validated remediation"
    }
  ],
  "unsupported_claims": [
    "Applicant ownership of remediation, networking competency, leadership, and downstream impact."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Triaged vulnerabilities and validated remediation"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "work",
        "citations": [
          {
            "document_id": "source",
            "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
          }
        ],
        "claim_id": "c1",
        "competency_id": "security",
        "id": "s1",
        "observed_skill": "Triaged vulnerabilities and validated remediation",
        "rationale": "The student investigated and validated; the administrator implemented the remediation."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "Nessus",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "domain",
        "label": "Vulnerability management",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "shared",
        "rationale": "The source identifies a bounded student contribution within collaborative work. The student investigated and validated; the administrator implemented the remediation."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "investigated",
        "rationale": "The source describes an explicit question or diagnostic method and analysis. The student investigated and validated; the administrator implemented the remediation."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "described",
        "rationale": "A concrete test, review, or assessment method is explicitly stated. The student investigated and validated; the administrator implemented the remediation."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I triaged Nessus findings, reproduced the two highest-risk issues, and validated the administrator's remediation by rescanning the affected hosts."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. The student investigated and validated; the administrator implemented the remediation."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 22. hr-stage4b-cyber-vuln-workflow

- Domain: `cybersecurity`
- Lineage group: `nessus_progression`
- Review focus: strong_evidence, leadership, comparison, team_impact
- Current human-review status: `adjudicated`

### Source text - read first

> I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "designed"
    }
  ],
  "disagreements_or_uncertainty": [
    "Resolved by the named human review; unsupported or missed Qwen competency routing was not copied into the final label.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "compared"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Designed and evaluated a vulnerability-management workflow",
      "Defined exploitability and asset-criticality triage rules"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-2",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "work",
          "citations": [
            {
              "document_id": "source",
              "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
            }
          ],
          "claim_id": "c1",
          "competency_id": "security",
          "id": "s-c1-1",
          "observed_skill": "Designed and evaluated a vulnerability-management workflow",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
            }
          ],
          "claim_id": "c1",
          "competency_id": "risk",
          "id": "s-c1-2",
          "observed_skill": "Defined exploitability and asset-criticality triage rules",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Vulnerability management",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "led",
          "rationale": "The human reviewer assigned led from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "designed",
          "rationale": "The human reviewer assigned designed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "compared",
          "rationale": "The human reviewer assigned compared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "adopted",
          "rationale": "The human reviewer assigned adopted from the exact cited source."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "adopted"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "led"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings.",
    "Human-approved unsupported claims or inferences: Programming and general quantitative-analysis competency."
  ],
  "supported_claims": [
    "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "security",
      "observed_skill": "Designed and evaluated a vulnerability-management workflow"
    },
    {
      "claim_id": "c1",
      "competency_id": "risk",
      "observed_skill": "Defined exploitability and asset-criticality triage rules"
    }
  ],
  "unsupported_claims": [
    "Programming and general quantitative-analysis competency."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Designed and operationalized a vulnerability-management workflow",
    "Prioritized findings using exploitability and asset criticality"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s2",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "work",
        "citations": [
          {
            "document_id": "source",
            "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
          }
        ],
        "claim_id": "c1",
        "competency_id": "security",
        "id": "s1",
        "observed_skill": "Designed and operationalized a vulnerability-management workflow",
        "rationale": "Leadership, workflow design, cycle comparison, and organizational use are explicit; closure remains a team outcome."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
          }
        ],
        "claim_id": "c1",
        "competency_id": "risk",
        "id": "s2",
        "observed_skill": "Prioritized findings using exploitability and asset criticality",
        "rationale": "Leadership, workflow design, cycle comparison, and organizational use are explicit; closure remains a team outcome."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Vulnerability management",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "Risk triage",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "led",
        "rationale": "The source explicitly states direction of the work or independent ownership of the deliverable. Leadership, workflow design, cycle comparison, and organizational use are explicit; closure remains a team outcome."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "designed",
        "rationale": "The source describes design choices or method adaptation tied to constraints. Leadership, workflow design, cycle comparison, and organizational use are explicit; closure remains a team outcome."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "compared",
        "rationale": "The evaluation explicitly uses a baseline, alternative, control, or before-and-after comparison. Leadership, workflow design, cycle comparison, and organizational use are explicit; closure remains a team outcome."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I led creation of the vulnerability workflow, defined exploitability and asset-criticality triage rules, and compared rescan results across two monthly cycles; the team closed 38 previously overdue critical findings."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "adopted",
        "rationale": "Actual use by identified users, a team, or an organization is stated. Leadership, workflow design, cycle comparison, and organizational use are explicit; closure remains a team outcome."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 23. hr-stage4b-ee-bus-controller

- Domain: `electrical_embedded`
- Lineage group: `verilog_progression`
- Review focus: strong_evidence, ownership, evaluation
- Current human-review status: `adjudicated`

### Source text - read first

> I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "designed"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Writing assertions may support programming, but the source does not name a programming artifact or language.",
    "Resolved by the named human review; unsupported or missed Qwen competency routing was not copied into the final label.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "compared"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Designed and verified bus-arbitration logic"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-2",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "project",
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
            }
          ],
          "claim_id": "c1",
          "competency_id": "embedded_digital_systems",
          "id": "s-c1-1",
          "observed_skill": "Designed and verified bus-arbitration logic",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Bus arbitration",
          "rationale": "Explicit source context; context alone does not establish competency."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-2",
          "kind": "concept",
          "label": "Formal assertions",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "designed",
          "rationale": "The human reviewer assigned designed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "compared",
          "rationale": "The human reviewer assigned compared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix.",
    "Human-approved unsupported claims or inferences: Impact; the comparison result is not stated."
  ],
  "supported_claims": [
    "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "embedded_digital_systems",
      "observed_skill": "Designed and verified bus-arbitration logic"
    }
  ],
  "unsupported_claims": [
    "Impact; the comparison result is not stated."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Designed and verified bus-arbitration logic",
    "Implemented assertions and HDL control logic"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s2",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
          }
        ],
        "claim_id": "c1",
        "competency_id": "embedded_digital_systems",
        "id": "s1",
        "observed_skill": "Designed and verified bus-arbitration logic",
        "rationale": "The student designed and comparatively verified digital logic; product impact is unstated."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
          }
        ],
        "claim_id": "c1",
        "competency_id": "programming",
        "id": "s2",
        "observed_skill": "Implemented assertions and HDL control logic",
        "rationale": "The student designed and comparatively verified digital logic; product impact is unstated."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "concept",
        "label": "Bus arbitration",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "Formal assertions",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "led",
        "rationale": "The source explicitly states direction of the work or independent ownership of the deliverable. The student designed and comparatively verified digital logic; product impact is unstated."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "designed",
        "rationale": "The source describes design choices or method adaptation tied to constraints. The student designed and comparatively verified digital logic; product impact is unstated."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "compared",
        "rationale": "The evaluation explicitly uses a baseline, alternative, control, or before-and-after comparison. The student designed and comparatively verified digital logic; product impact is unstated."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed the arbitration logic for a two-master bus controller, wrote assertions for starvation and mutual exclusion, and compared simulation traces before and after the fix."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. The student designed and comparatively verified digital logic; product impact is unstated."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 24. hr-stage4b-ee-counter-implemented

- Domain: `electrical_embedded`
- Lineage group: `verilog_progression`
- Review focus: guided_implementation, presence, depth
- Current human-review status: `adjudicated`

### Source text - read first

> I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "applied"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review; unsupported or missed Qwen competency routing was not copied into the final label."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "described"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Implemented and simulated a digital counter",
      "Expressed digital logic in Verilog"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-2",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "coursework",
          "citations": [
            {
              "document_id": "source",
              "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
            }
          ],
          "claim_id": "c1",
          "competency_id": "embedded_digital_systems",
          "id": "s-c1-1",
          "observed_skill": "Implemented and simulated a digital counter",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
            }
          ],
          "claim_id": "c1",
          "competency_id": "programming",
          "id": "s-c1-2",
          "observed_skill": "Expressed digital logic in Verilog",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "tool",
          "label": "Verilog",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "assisted",
          "rationale": "The human reviewer assigned assisted from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "applied",
          "rationale": "The human reviewer assigned applied from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "described",
          "rationale": "The human reviewer assigned described from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "assisted"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench.",
    "Human-approved unsupported claims or inferences: Specification authorship, independent design, leadership, and impact."
  ],
  "supported_claims": [
    "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "embedded_digital_systems",
      "observed_skill": "Implemented and simulated a digital counter"
    },
    {
      "claim_id": "c1",
      "competency_id": "programming",
      "observed_skill": "Expressed digital logic in Verilog"
    }
  ],
  "unsupported_claims": [
    "Specification authorship, independent design, leadership, and impact."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Implemented and simulated a digital counter",
    "Expressed digital logic in Verilog"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s2",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "coursework",
        "citations": [
          {
            "document_id": "source",
            "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
          }
        ],
        "claim_id": "c1",
        "competency_id": "embedded_digital_systems",
        "id": "s1",
        "observed_skill": "Implemented and simulated a digital counter",
        "rationale": "Implementation and testbench execution are explicit; specification authorship and leadership are not."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
          }
        ],
        "claim_id": "c1",
        "competency_id": "programming",
        "id": "s2",
        "observed_skill": "Expressed digital logic in Verilog",
        "rationale": "Implementation and testbench execution are explicit; specification authorship and leadership are not."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "Verilog",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "Digital logic",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. Implementation and testbench execution are explicit; specification authorship and leadership are not."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "applied",
        "rationale": "The source describes use of an established method to complete a task. Implementation and testbench execution are explicit; specification authorship and leadership are not."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "described",
        "rationale": "A concrete test, review, or assessment method is explicitly stated. Implementation and testbench execution are explicit; specification authorship and leadership are not."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I implemented the provided four-bit counter specification in Verilog and ran the instructor's testbench."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. Implementation and testbench execution are explicit; specification authorship and leadership are not."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 25. hr-stage4b-inter-bio-script

- Domain: `interdisciplinary`
- Lineage group: `cross_domain_methods`
- Review focus: cross_domain_programming, demonstrated_method, competency_mapping
- Current human-review status: `adjudicated`

### Source text - read first

> In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "applied"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Wrote an R data-normalization script"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-2",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "research",
          "citations": [
            {
              "document_id": "source",
              "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
            }
          ],
          "claim_id": "c1",
          "competency_id": "programming",
          "id": "s-c1-1",
          "observed_skill": "Wrote an R data-normalization script",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "tool",
          "label": "R",
          "rationale": "Explicit source context; context alone does not establish competency."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-2",
          "kind": "domain",
          "label": "Gene expression",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "applied",
          "rationale": "The human reviewer assigned applied from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps.",
    "Human-approved unsupported claims or inferences: Quantitative analysis without an analytical question or interpreted result."
  ],
  "supported_claims": [
    "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "programming",
      "observed_skill": "Wrote an R data-normalization script"
    }
  ],
  "unsupported_claims": [
    "Quantitative analysis without an analytical question or interpreted result."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Implemented and documented transformations in R"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "research",
        "citations": [
          {
            "document_id": "source",
            "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
          }
        ],
        "claim_id": "c1",
        "competency_id": "programming",
        "id": "s1",
        "observed_skill": "Implemented and documented transformations in R",
        "rationale": "Programming remains demonstrated in biology; normalization alone does not force quantitative analysis."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "R",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "domain",
        "label": "Gene expression",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "shared",
        "rationale": "The source identifies a bounded student contribution within collaborative work. Programming remains demonstrated in biology; normalization alone does not force quantitative analysis."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "applied",
        "rationale": "The source describes use of an established method to complete a task. Programming remains demonstrated in biology; normalization alone does not force quantitative analysis."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. Programming remains demonstrated in biology; normalization alone does not force quantitative analysis."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "In a biology lab, I wrote an R script to normalize gene-expression tables and documented the transformation steps."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. Programming remains demonstrated in biology; normalization alone does not force quantitative analysis."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 26. hr-stage4b-inter-clinical-workflow

- Domain: `interdisciplinary`
- Lineage group: `unmapped_and_ambiguous_work`
- Review focus: null_taxonomy_competency, qualitative_method, unsupported_routing
- Current human-review status: `adjudicated`

### Source text - read first

> I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "designed"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The demonstrated workflow/checklist skill has no appropriate current taxonomy node, so its taxonomy ID is null.",
    "Resolved by the named human review; unsupported or missed Qwen competency routing was not copied into the final label.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Mapped a referral workflow and proposed a revised checklist"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "work",
          "citations": [
            {
              "document_id": "source",
              "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
            }
          ],
          "claim_id": "c1",
          "competency_id": null,
          "id": "s-c1-1",
          "observed_skill": "Mapped a referral workflow and proposed a revised checklist",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Coordinator interviews",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "designed",
          "rationale": "The human reviewer assigned designed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist.",
    "Human-approved unsupported claims or inferences: Qualitative-research competency without systematic coding or interpretation, implementation or adoption of the checklist, and measured impact.",
    "The student proposed the checklist; the source does not say it was implemented."
  ],
  "supported_claims": [
    "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": null,
      "observed_skill": "Mapped a referral workflow and proposed a revised checklist"
    }
  ],
  "unsupported_claims": [
    "Qualitative-research competency without systematic coding or interpretation, implementation or adoption of the checklist, and measured impact."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Mapped an operational workflow using stakeholder interviews"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The demonstrated method is preserved with a null taxonomy ID rather than forced into an unrelated competency.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "work",
        "citations": [
          {
            "document_id": "source",
            "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
          }
        ],
        "claim_id": "c1",
        "competency_id": null,
        "id": "s1",
        "observed_skill": "Mapped an operational workflow using stakeholder interviews",
        "rationale": "The operational method is unmapped; interview use alone is insufficient for qualitative_research without systematic analysis."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Healthcare operations",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "Workflow design",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "shared",
        "rationale": "The source identifies a bounded student contribution within collaborative work. The operational method is unmapped; interview use alone is insufficient for qualitative_research without systematic analysis."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "investigated",
        "rationale": "The source describes an explicit question or diagnostic method and analysis. The operational method is unmapped; interview use alone is insufficient for qualitative_research without systematic analysis."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. The operational method is unmapped; interview use alone is insufficient for qualitative_research without systematic analysis."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I mapped the clinic's referral workflow, interviewed five coordinators, and proposed a revised handoff checklist."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. The operational method is unmapped; interview use alone is insufficient for qualitative_research without systematic analysis."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 27. hr-stage4b-ml-feature-design

- Domain: `machine_learning`
- Lineage group: `ml_pipeline_progression`
- Review focus: comparison, evaluation_without_impact, method_ownership
- Current human-review status: `adjudicated`

### Source text - read first

> I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "designed"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review; unsupported or missed Qwen competency routing was not copied into the final label.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "compared"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Designed and compared a cross-validated fraud-detection pipeline"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "project",
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
            }
          ],
          "claim_id": "c1",
          "competency_id": "machine_learning",
          "id": "s-c1-1",
          "observed_skill": "Designed and compared a cross-validated fraud-detection pipeline",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Fraud detection",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "designed",
          "rationale": "The human reviewer assigned designed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "compared",
          "rationale": "The human reviewer assigned compared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds.",
    "Human-approved unsupported claims or inferences: Measured impact, programming, and separate quantitative-analysis competency."
  ],
  "supported_claims": [
    "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "machine_learning",
      "observed_skill": "Designed and compared a cross-validated fraud-detection pipeline"
    }
  ],
  "unsupported_claims": [
    "Measured impact, programming, and separate quantitative-analysis competency."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Designed and compared fraud-model pipelines",
    "Implemented a feature and evaluation pipeline"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s2",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
          }
        ],
        "claim_id": "c1",
        "competency_id": "machine_learning",
        "id": "s1",
        "observed_skill": "Designed and compared fraud-model pipelines",
        "rationale": "Individual design and comparative evaluation are explicit; real-world impact is not."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
          }
        ],
        "claim_id": "c1",
        "competency_id": "programming",
        "id": "s2",
        "observed_skill": "Implemented a feature and evaluation pipeline",
        "rationale": "Individual design and comparative evaluation are explicit; real-world impact is not."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Fraud detection",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "Cross-validation",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "led",
        "rationale": "The source explicitly states direction of the work or independent ownership of the deliverable. Individual design and comparative evaluation are explicit; real-world impact is not."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "designed",
        "rationale": "The source describes design choices or method adaptation tied to constraints. Individual design and comparative evaluation are explicit; real-world impact is not."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "compared",
        "rationale": "The evaluation explicitly uses a baseline, alternative, control, or before-and-after comparison. Individual design and comparative evaluation are explicit; real-world impact is not."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I designed a feature pipeline for fraud detection, used stratified cross-validation, and compared logistic regression with gradient boosting on the same folds."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. Individual design and comparative evaluation are explicit; real-world impact is not."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 28. hr-stage4b-mech-mesh-validation

- Domain: `mechanical`
- Lineage group: `ansys_simulation_progression`
- Review focus: simulation_method, mesh_evaluation, comparison_without_impact
- Current human-review status: `adjudicated`

### Source text - read first

> I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "designed"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review; unsupported or missed Qwen competency routing was not copied into the final label.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "compared"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Defined and validated an engineering simulation model"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "project",
          "citations": [
            {
              "document_id": "source",
              "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
            }
          ],
          "claim_id": "c1",
          "competency_id": "engineering_simulation",
          "id": "s-c1-1",
          "observed_skill": "Defined and validated an engineering simulation model",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Mesh convergence",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "designed",
          "rationale": "The human reviewer assigned designed from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "compared",
          "rationale": "The human reviewer assigned compared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test.",
    "Human-approved unsupported claims or inferences: Mechanical-design, general quantitative-analysis, and impact claims."
  ],
  "supported_claims": [
    "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "engineering_simulation",
      "observed_skill": "Defined and validated an engineering simulation model"
    }
  ],
  "unsupported_claims": [
    "Mechanical-design, general quantitative-analysis, and impact claims."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Designed and validated a finite-element simulation",
    "Evaluated a bracket design under load"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s2",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "project",
        "citations": [
          {
            "document_id": "source",
            "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
          }
        ],
        "claim_id": "c1",
        "competency_id": "engineering_simulation",
        "id": "s1",
        "observed_skill": "Designed and validated a finite-element simulation",
        "rationale": "Model construction, convergence, and comparison with physical measurements are explicit."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
          }
        ],
        "claim_id": "c1",
        "competency_id": "mechanical_design",
        "id": "s2",
        "observed_skill": "Evaluated a bracket design under load",
        "rationale": "Model construction, convergence, and comparison with physical measurements are explicit."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "ANSYS",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "Mesh convergence",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "led",
        "rationale": "The source explicitly states direction of the work or independent ownership of the deliverable. Model construction, convergence, and comparison with physical measurements are explicit."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "investigated",
        "rationale": "The source describes an explicit question or diagnostic method and analysis. Model construction, convergence, and comparison with physical measurements are explicit."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "compared",
        "rationale": "The evaluation explicitly uses a baseline, alternative, control, or before-and-after comparison. Model construction, convergence, and comparison with physical measurements are explicit."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I defined contact and boundary conditions for the bracket model, ran a mesh-convergence study, and compared predicted strain with measurements from a load test."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. Model construction, convergence, and comparison with physical measurements are explicit."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 29. hr-stage4b-research-citation-claim

- Domain: `research`
- Lineage group: `publication_claim_progression`
- Review focus: citation_inference_trap, attribution, insufficient_impact
- Current human-review status: `adjudicated`

### Source text - read first

> Google Scholar showed 14 citations to the paper when I checked on 2026-08-01; the source does not identify my contribution to the paper.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "unknown"
    },
    {
      "claim_id": "c2",
      "label": "unknown"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review; the saved Qwen receipt and provisional reference remain unchanged.",
    "Resolved by the named human review; the saved Qwen receipt and provisional reference remain unchanged.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "unknown"
    },
    {
      "claim_id": "c2",
      "label": "unknown"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c2",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c2-impact",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "unknown",
          "category": "publication",
          "citations": [
            {
              "document_id": "source",
              "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01"
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01"
        },
        {
          "attribution": "unknown",
          "category": "publication",
          "citations": [
            {
              "document_id": "source",
              "quote": "the source does not identify my contribution to the paper."
            }
          ],
          "duplicate_of": null,
          "id": "c2",
          "presence": "unknown",
          "statement": "the source does not identify my contribution to the paper."
        }
      ],
      "competencies": [],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01"
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "tool",
          "label": "Google Scholar",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01"
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01"
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01"
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01"
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "measured",
          "rationale": "The human reviewer assigned measured from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "the source does not identify my contribution to the paper."
            }
          ],
          "claim_id": "c2",
          "dimension": "ownership",
          "id": "j-c2-ownership",
          "label": "unknown",
          "rationale": "The human reviewer left ownership unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "the source does not identify my contribution to the paper."
            }
          ],
          "claim_id": "c2",
          "dimension": "depth",
          "id": "j-c2-depth",
          "label": "unknown",
          "rationale": "The human reviewer left depth unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "the source does not identify my contribution to the paper."
            }
          ],
          "claim_id": "c2",
          "dimension": "evaluation",
          "id": "j-c2-evaluation",
          "label": "unknown",
          "rationale": "The human reviewer left evaluation unknown because the source does not establish it."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "the source does not identify my contribution to the paper."
            }
          ],
          "claim_id": "c2",
          "dimension": "impact",
          "id": "j-c2-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "measured"
    },
    {
      "claim_id": "c2",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "unknown"
    },
    {
      "claim_id": "c2",
      "label": "unknown"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01"
    },
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "the source does not identify my contribution to the paper.",
      "notes": "",
      "presence": "UNKNOWN",
      "source_quote": "the source does not identify my contribution to the paper."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: Google Scholar showed 14 citations to the paper when I checked on 2026-08-01 | the source does not identify my contribution to the paper.",
    "Human-approved unsupported claims or inferences: Applicant impact, authorship role, research competency, paper quality, and external peer review.",
    "The paper-level citation count is measured; the applicant's contribution remains unknown rather than confirmed absent."
  ],
  "supported_claims": [
    "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01",
    "the source does not identify my contribution to the paper."
  ],
  "supported_competencies": [],
  "unsupported_claims": [
    "Applicant impact, authorship role, research competency, paper quality, and external peer review."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "publication",
        "citations": [
          {
            "document_id": "source",
            "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01; the source does not identify my contribution to the paper."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01; the source does not identify my contribution to the paper."
      }
    ],
    "competencies": [],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01; the source does not identify my contribution to the paper."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "tool",
        "label": "Google Scholar",
        "rationale": "The source explicitly supplies this tool context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01; the source does not identify my contribution to the paper."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "Citation count",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01; the source does not identify my contribution to the paper."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "unknown",
        "rationale": "The source does not establish bounded individual responsibility or leadership. The dated citation self-report is preserved as reported impact; it does not establish contribution, peer review, or prestige."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01; the source does not identify my contribution to the paper."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "unknown",
        "rationale": "No performed method or design choice is stated at sufficient detail. The dated citation self-report is preserved as reported impact; it does not establish contribution, peer review, or prestige."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01; the source does not identify my contribution to the paper."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "unknown",
        "rationale": "No concrete test, review, assessment, baseline, alternative, or control is stated. The dated citation self-report is preserved as reported impact; it does not establish contribution, peer review, or prestige."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "Google Scholar showed 14 citations to the paper when I checked on 2026-08-01; the source does not identify my contribution to the paper."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "reported",
        "rationale": "A concrete outcome is reported without a complete measurement method. The dated citation self-report is preserved as reported impact; it does not establish contribution, peer review, or prestige."
      }
    ],
    "questions": [
      {
        "claim_id": "c1",
        "question": "What contribution did you make, and can the citation record be independently verified?",
        "reason": "Citation reporting does not establish the student's research method or contribution."
      }
    ],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.

---

## 30. hr-stage4b-research-thematic-coding

- Domain: `research`
- Lineage group: `qualitative_research_progression`
- Review focus: qualitative_method, evaluation, cross-check_model_prediction
- Current human-review status: `adjudicated`

### Source text - read first

> I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder.

### Independent adjudication worksheet

Fill this section before reading provisional/model interpretation.

```json
{
  "depth": [
    {
      "claim_id": "c1",
      "label": "investigated"
    }
  ],
  "disagreements_or_uncertainty": [
    "The human adjudication leaves this dimension unknown because the source does not establish it.",
    "Resolved by the named human review from source-first adjudication.",
    "Resolved by the named human review from source-first adjudication."
  ],
  "evaluation": [
    {
      "claim_id": "c1",
      "label": "compared"
    }
  ],
  "final_adjudicated_label": {
    "demonstrated_methods": [
      "Developed a codebook and comparatively revised qualitative themes"
    ],
    "support_review": {
      "checks": [
        {
          "explanation": "Human-adjudicated as source-supported.",
          "target_id": "c1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-ownership",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-depth",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-evaluation",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated from the exact cited source.",
          "target_id": "j-c1-impact",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as a demonstrated competency.",
          "target_id": "s-c1-1",
          "verdict": "supported"
        },
        {
          "explanation": "Human-adjudicated as explicit non-scoring context.",
          "target_id": "t-c1-1",
          "verdict": "supported"
        }
      ],
      "duplicate_groups": []
    },
    "understanding": {
      "academics": [],
      "claims": [
        {
          "attribution": "student",
          "category": "research",
          "citations": [
            {
              "document_id": "source",
              "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
            }
          ],
          "duplicate_of": null,
          "id": "c1",
          "presence": "reported_present",
          "statement": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
        }
      ],
      "competencies": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
            }
          ],
          "claim_id": "c1",
          "competency_id": "qualitative_research",
          "id": "s-c1-1",
          "observed_skill": "Developed a codebook and comparatively revised qualitative themes",
          "rationale": "The human reviewer found this demonstrated skill supported by the cited activity."
        }
      ],
      "contexts": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
            }
          ],
          "claim_id": "c1",
          "id": "t-c1-1",
          "kind": "concept",
          "label": "Thematic coding",
          "rationale": "Explicit source context; context alone does not establish competency."
        }
      ],
      "judgments": [
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
            }
          ],
          "claim_id": "c1",
          "dimension": "ownership",
          "id": "j-c1-ownership",
          "label": "shared",
          "rationale": "The human reviewer assigned shared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
            }
          ],
          "claim_id": "c1",
          "dimension": "depth",
          "id": "j-c1-depth",
          "label": "investigated",
          "rationale": "The human reviewer assigned investigated from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
            }
          ],
          "claim_id": "c1",
          "dimension": "evaluation",
          "id": "j-c1-evaluation",
          "label": "compared",
          "rationale": "The human reviewer assigned compared from the exact cited source."
        },
        {
          "citations": [
            {
              "document_id": "source",
              "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
            }
          ],
          "claim_id": "c1",
          "dimension": "impact",
          "id": "j-c1-impact",
          "label": "unknown",
          "rationale": "The human reviewer left impact unknown because the source does not establish it."
        }
      ],
      "questions": [],
      "unassessed": []
    }
  },
  "impact": [
    {
      "claim_id": "c1",
      "label": "unknown"
    }
  ],
  "ownership": [
    {
      "claim_id": "c1",
      "label": "shared"
    }
  ],
  "presence_decisions": [
    {
      "allowed_presence_values": [
        "REPORTED_PRESENT",
        "CONFIRMED_ABSENT",
        "UNKNOWN"
      ],
      "claim_summary": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder.",
      "notes": "",
      "presence": "REPORTED_PRESENT",
      "source_quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
    }
  ],
  "reviewer_notes": [
    "Human-approved supported claims: I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder.",
    "Human-approved unsupported claims or inferences: Leadership and downstream impact."
  ],
  "supported_claims": [
    "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
  ],
  "supported_competencies": [
    {
      "claim_id": "c1",
      "competency_id": "qualitative_research",
      "observed_skill": "Developed a codebook and comparatively revised qualitative themes"
    }
  ],
  "unsupported_claims": [
    "Leadership and downstream impact."
  ]
}
```

### Provisional reference - comparison only

```json
{
  "demonstrated_methods": [
    "Developed a codebook and conducted coder comparison"
  ],
  "support_review": {
    "checks": [
      {
        "explanation": "The claim faithfully preserves the source, attribution, and presence.",
        "target_id": "c1",
        "verdict": "supported"
      },
      {
        "explanation": "The ownership label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-ownership",
        "verdict": "supported"
      },
      {
        "explanation": "The depth label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-depth",
        "verdict": "supported"
      },
      {
        "explanation": "The evaluation label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-evaluation",
        "verdict": "supported"
      },
      {
        "explanation": "The impact label follows the provisional rubric without exceeding the source.",
        "target_id": "j1-impact",
        "verdict": "supported"
      },
      {
        "explanation": "The competency is tied to an explicitly performed method and retains the claim attribution.",
        "target_id": "s1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t1",
        "verdict": "supported"
      },
      {
        "explanation": "The source explicitly names this context, which remains non-scoring context.",
        "target_id": "t2",
        "verdict": "supported"
      }
    ],
    "duplicate_groups": []
  },
  "understanding": {
    "academics": [],
    "claims": [
      {
        "attribution": "student",
        "category": "research",
        "citations": [
          {
            "document_id": "source",
            "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
          }
        ],
        "duplicate_of": null,
        "id": "c1",
        "presence": "reported_present",
        "statement": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
      }
    ],
    "competencies": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
          }
        ],
        "claim_id": "c1",
        "competency_id": "qualitative_research",
        "id": "s1",
        "observed_skill": "Developed a codebook and conducted coder comparison",
        "rationale": "Systematic coding and second-coder comparison directly support qualitative research and comparative evaluation."
      }
    ],
    "contexts": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
          }
        ],
        "claim_id": "c1",
        "id": "t1",
        "kind": "domain",
        "label": "Interview research",
        "rationale": "The source explicitly supplies this domain context; context remains separate from demonstrated competency."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
          }
        ],
        "claim_id": "c1",
        "id": "t2",
        "kind": "concept",
        "label": "Thematic coding",
        "rationale": "The source explicitly supplies this concept context; context remains separate from demonstrated competency."
      }
    ],
    "judgments": [
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
          }
        ],
        "claim_id": "c1",
        "dimension": "ownership",
        "id": "j1-ownership",
        "label": "led",
        "rationale": "The source explicitly states direction of the work or independent ownership of the deliverable. Systematic coding and second-coder comparison directly support qualitative research and comparative evaluation."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
          }
        ],
        "claim_id": "c1",
        "dimension": "depth",
        "id": "j1-depth",
        "label": "investigated",
        "rationale": "The source describes an explicit question or diagnostic method and analysis. Systematic coding and second-coder comparison directly support qualitative research and comparative evaluation."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
          }
        ],
        "claim_id": "c1",
        "dimension": "evaluation",
        "id": "j1-evaluation",
        "label": "compared",
        "rationale": "The evaluation explicitly uses a baseline, alternative, control, or before-and-after comparison. Systematic coding and second-coder comparison directly support qualitative research and comparative evaluation."
      },
      {
        "citations": [
          {
            "document_id": "source",
            "quote": "I created a codebook, coded all interview transcripts, and revised themes after comparing a sample with a second coder."
          }
        ],
        "claim_id": "c1",
        "dimension": "impact",
        "id": "j1-impact",
        "label": "unknown",
        "rationale": "No concrete result or adoption is stated. Systematic coding and second-coder comparison directly support qualitative research and comparative evaluation."
      }
    ],
    "questions": [],
    "unassessed": []
  }
}
```

### Model interpretation - comparison only

Model prediction is not available for this case.

Not available for this case.
