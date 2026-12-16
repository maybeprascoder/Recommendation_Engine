# Frozen evaluation exposure audit

Repository QA receipts and manifests, local data/reviews artifacts, and case-specific Python references in qa/tests/src. Generic schema validation and shared fixture availability are not semantic calibration. External/private activity and semantic relatives under other lineage names are unknown. No-recorded-exposure does not mean untouched.

The historical 25-case holdout is development-exposed. All 100 original
cases have diagnostic exposure, including failed calls. Three synthetic
cases have targeted code/test exposure; their nine siblings are excluded.

| Membership | Cases | Whole lineages |
| --- | ---: | ---: |
| evaluation | 80 | 20 |
| development_exposed | 112 | 37 |
| unassigned_reserve | 308 | 77 |

## Excluded from evaluation

Evidence paths and hashes are retained per case in manifest.json.

| Case ID | Lineage | Exposure |
| --- | --- | --- |
| hr-civil-structural-design | structural_engineering_evidence | direct evidence |
| hr-computer-science-programming | programming_evidence | direct evidence |
| hr-cybersecurity-packet-analysis | network_security_evidence | direct evidence |
| hr-electrical-embedded-design | embedded_digital_systems_evidence | direct evidence |
| hr-machine-learning-evaluation | machine_learning_evidence | direct evidence |
| hr-mechanical-simulation | mechanical_simulation_evidence | direct evidence |
| hr-qualitative-research | qualitative_research_evidence | direct evidence |
| hr-stage4b-bio-ml-pipeline | nlp_cross_domain | direct evidence |
| hr-stage4b-civil-autocad-bare | drafting_to_design | direct evidence |
| hr-stage4b-civil-design-absent | structural_team_and_absence | direct evidence |
| hr-stage4b-civil-drafting-guided | drafting_to_design | direct evidence |
| hr-stage4b-civil-etabs-bare | etabs_progression | direct evidence |
| hr-stage4b-civil-etabs-model | etabs_progression | direct evidence |
| hr-stage4b-civil-load-analysis | etabs_progression | direct evidence |
| hr-stage4b-civil-load-number-trap | structural_team_and_absence | direct evidence |
| hr-stage4b-civil-member-design | etabs_progression | direct evidence |
| hr-stage4b-civil-retaining-wall | drafting_to_design | direct evidence |
| hr-stage4b-civil-simulation-compare | structural_team_and_absence | direct evidence |
| hr-stage4b-civil-team-analysis | structural_team_and_absence | direct evidence |
| hr-stage4b-crypto-test-vectors | security_inference_traps | direct evidence |
| hr-stage4b-cs-architected-vague | service_ownership_and_systems | direct evidence |
| hr-stage4b-cs-assisted-bugfix | software_delivery_progression | direct evidence |
| hr-stage4b-cs-cache-design | software_delivery_progression | direct evidence |
| hr-stage4b-cs-cloud-template | service_ownership_and_systems | direct evidence |
| hr-stage4b-cs-memory-investigation | service_ownership_and_systems | direct evidence |
| hr-stage4b-cs-parser-owned | programming_progression | direct evidence |
| hr-stage4b-cs-runbook-script | programming_progression | direct evidence |
| hr-stage4b-cs-shared-api | software_delivery_progression | direct evidence |
| hr-stage4b-cs-sql-bare | programming_progression | direct evidence |
| hr-stage4b-cs-team-retry | service_ownership_and_systems | direct evidence |
| hr-stage4b-cs-tools-context | software_delivery_progression | direct evidence |
| hr-stage4b-cyber-kali-bare | security_inference_traps | direct evidence |
| hr-stage4b-cyber-nessus-bare | nessus_progression | direct evidence |
| hr-stage4b-cyber-nessus-guided | nessus_progression | direct evidence |
| hr-stage4b-cyber-remediation-validation | nessus_progression | direct evidence |
| hr-stage4b-cyber-title-vague | security_inference_traps | direct evidence |
| hr-stage4b-cyber-vuln-workflow | nessus_progression | direct evidence |
| hr-stage4b-dashboard-reporting | data_analysis_boundaries | direct evidence |
| hr-stage4b-data-cleaning-code | data_analysis_boundaries | direct evidence |
| hr-stage4b-ee-arduino-bare | arduino_progression | direct evidence |
| hr-stage4b-ee-arduino-tutorial | arduino_progression | direct evidence |
| hr-stage4b-ee-bus-controller | verilog_progression | direct evidence |
| hr-stage4b-ee-control-adopted | arduino_progression | direct evidence |
| hr-stage4b-ee-counter-implemented | verilog_progression | direct evidence |
| hr-stage4b-ee-matlab-circuit | electrical_boundary_cases | direct evidence |
| hr-stage4b-ee-sensor-calibration | arduino_progression | direct evidence |
| hr-stage4b-ee-team-pcb | electrical_boundary_cases | direct evidence |
| hr-stage4b-ee-verilog-bare | verilog_progression | direct evidence |
| hr-stage4b-inter-bio-script | cross_domain_methods | direct evidence |
| hr-stage4b-inter-clinical-workflow | unmapped_and_ambiguous_work | direct evidence |
| hr-stage4b-inter-digital-installation | cross_domain_methods | direct evidence |
| hr-stage4b-inter-drone-mixed | unmapped_and_ambiguous_work | direct evidence |
| hr-stage4b-inter-env-sensor | cross_domain_methods | direct evidence |
| hr-stage4b-inter-finance-workflow | cross_domain_methods | direct evidence |
| hr-stage4b-inter-missing-domain | unmapped_and_ambiguous_work | direct evidence |
| hr-stage4b-inter-policy-analysis | unmapped_and_ambiguous_work | direct evidence |
| hr-stage4b-mech-alternatives | solidworks_progression | direct evidence |
| hr-stage4b-mech-ansys-bare | ansys_simulation_progression | direct evidence |
| hr-stage4b-mech-assembly-fit | solidworks_progression | direct evidence |
| hr-stage4b-mech-cad-guided | solidworks_progression | direct evidence |
| hr-stage4b-mech-fabricated-not-designed | mechanical_ownership_traps | direct evidence |
| hr-stage4b-mech-mesh-validation | ansys_simulation_progression | direct evidence |
| hr-stage4b-mech-solidworks-bare | solidworks_progression | direct evidence |
| hr-stage4b-mech-team-built | mechanical_ownership_traps | direct evidence |
| hr-stage4b-mech-thermal-sim | ansys_simulation_progression | direct evidence |
| hr-stage4b-ml-feature-design | ml_pipeline_progression | direct evidence |
| hr-stage4b-ml-improved-vague | data_analysis_boundaries | direct evidence |
| hr-stage4b-ml-pytorch-bare | ml_pipeline_progression | direct evidence |
| hr-stage4b-ml-team-component | ml_pipeline_progression | direct evidence |
| hr-stage4b-ml-tutorial-classifier | ml_pipeline_progression | direct evidence |
| hr-stage4b-net-guided-capture | wireshark_progression | direct evidence |
| hr-stage4b-net-migration-led | wireshark_progression | direct evidence |
| hr-stage4b-net-retransmission-debug | wireshark_progression | direct evidence |
| hr-stage4b-net-wireshark-bare | wireshark_progression | direct evidence |
| hr-stage4b-nlp-bert-bare | nlp_cross_domain | direct evidence |
| hr-stage4b-nlp-error-analysis | nlp_cross_domain | direct evidence |
| hr-stage4b-research-citation-claim | publication_claim_progression | direct evidence |
| hr-stage4b-research-interviews-only | qualitative_research_progression | direct evidence |
| hr-stage4b-research-paper-bare | publication_claim_progression | direct evidence |
| hr-stage4b-research-peer-reviewed-explicit | publication_claim_progression | direct evidence |
| hr-stage4b-research-preprint-method | publication_claim_progression | direct evidence |
| hr-stage4b-research-team-mixed-method | qualitative_research_progression | direct evidence |
| hr-stage4b-research-thematic-coding | qualitative_research_progression | direct evidence |
| hr-stage4b-soc-team-attribution | security_inference_traps | direct evidence |
| hr-stage4b-stats-ab-test | data_analysis_boundaries | direct evidence |
| hr-stage4b-teach-adaptive-course | teaching_progression | direct evidence |
| hr-stage4b-teach-curriculum-team | academic_contribution_boundaries | direct evidence |
| hr-stage4b-teach-grading-only | teaching_progression | direct evidence |
| hr-stage4b-teach-mentor-vague | academic_contribution_boundaries | direct evidence |
| hr-stage4b-teach-ta-title | teaching_progression | direct evidence |
| hr-stage4b-teach-tutoring | teaching_progression | direct evidence |
| hr-stage4b-trap-action-verb | unsupported_inference_traps | direct evidence |
| hr-stage4b-trap-comparison-impact | unsupported_inference_traps | direct evidence |
| hr-stage4b-trap-metric-quant | unsupported_inference_traps | direct evidence |
| hr-stage4b-trap-networking-absent | presence_and_attribution_traps | direct evidence |
| hr-stage4b-trap-publication-prestige | unsupported_inference_traps | direct evidence |
| hr-stage4b-trap-resume-silent | presence_and_attribution_traps | direct evidence |
| hr-stage4b-trap-third-party | presence_and_attribution_traps | direct evidence |
| hr-stage4b-trap-unmapped-drafting | presence_and_attribution_traps | direct evidence |
| hr-synthetic-v1-civil-beam-analysis-01 | syn-v1-civil-beam-analysis | lineage sibling |
| hr-synthetic-v1-civil-beam-analysis-02 | syn-v1-civil-beam-analysis | lineage sibling |
| hr-synthetic-v1-civil-beam-analysis-03 | syn-v1-civil-beam-analysis | lineage sibling |
| hr-synthetic-v1-civil-beam-analysis-04 | syn-v1-civil-beam-analysis | direct evidence |
| hr-synthetic-v1-interdisciplinary-clinic-workflow-01 | syn-v1-interdisciplinary-clinic-workflow | lineage sibling |
| hr-synthetic-v1-interdisciplinary-clinic-workflow-02 | syn-v1-interdisciplinary-clinic-workflow | direct evidence |
| hr-synthetic-v1-interdisciplinary-clinic-workflow-03 | syn-v1-interdisciplinary-clinic-workflow | lineage sibling |
| hr-synthetic-v1-interdisciplinary-clinic-workflow-04 | syn-v1-interdisciplinary-clinic-workflow | lineage sibling |
| hr-synthetic-v1-research-peer-review-01 | syn-v1-research-peer-review | lineage sibling |
| hr-synthetic-v1-research-peer-review-02 | syn-v1-research-peer-review | direct evidence |
| hr-synthetic-v1-research-peer-review-03 | syn-v1-research-peer-review | lineage sibling |
| hr-synthetic-v1-research-peer-review-04 | syn-v1-research-peer-review | lineage sibling |
| hr-teaching-instruction | teaching_instruction_evidence | direct evidence |
