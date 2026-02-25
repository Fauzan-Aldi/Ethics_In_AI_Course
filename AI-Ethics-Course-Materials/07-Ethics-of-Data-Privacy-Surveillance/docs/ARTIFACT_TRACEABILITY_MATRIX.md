# Artifact Traceability Matrix

This matrix links lifecycle controls to concrete files in the repository.

| Lifecycle Stage | Control Objective | Primary Artifact(s) | Owner Role |
|---|---|---|---|
| Scope and Risk Classification | Determine high-impact obligations and legal hooks | `report/evidence/AIA.json` | AI Project Lead + Compliance |
| Data Governance | Record provenance, limitations, and privacy assumptions | `report/evidence/datasheet.md` | Data Governance + Privacy |
| Model Build and Registration | Ensure reproducibility and accountable versioning | `report/evidence/model_registry.json` | Data Science Lead |
| Model Transparency | Document intended use, limits, and warnings | `report/evidence/model_card.md` | AI Ethics Team |
| Performance Evaluation | Capture global and subgroup performance evidence | `report/evidence/evaluation_report.md` | ML Evaluation Owner |
| Fairness Control | Measure disparities and mitigation outcomes | `report/evidence/bias_audit.md` | HR Analytics + Compliance |
| Robustness and Security | Stress test under shift, noise, and manipulation | `report/evidence/robustness_redteam.md` | Model Risk + Security |
| Logging and Traceability | Reconstruct decision events and model versions | `report/evidence/logging_schema.json`, `report/evidence/inference_logs.csv` | MLOps |
| Post-deployment Monitoring | Detect drift and trigger remediation | `report/evidence/monitoring_report.md` | Operations Team |
| Incident Response | Contain and remediate serious events | `report/evidence/incident_report.md` | Incident Response Lead |
| Compliance Mapping | Show obligation to control to evidence chain | `report/evidence/compliance_mapping.csv` | Compliance Officer |
| Governance Accountability | Define role ownership and approval chain | `report/evidence/governance_raci.csv` | Executive Owner |
| Oversight and Assurance | Define audit cadence and retention policy | `report/evidence/audit_plan.md` | Compliance + Internal Audit |
| Reporting | Summarize work in publication format | `report/ieee/main.tex`, `report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf` | Report Owner |

## Integrity Layer

- Manifest metadata: `report/evidence/manifest.json`
- File hashes: `report/evidence/manifest.sha256`
- Validation script: `scripts/validate_project.sh`
