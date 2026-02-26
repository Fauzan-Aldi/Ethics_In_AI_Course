# Domain Governance Checklist

## Audit Artifacts

| domain | required_artifacts | review_cadence |
|---|---|---|
| healthcare | risk_register; model_card; data_lineage; incident_log; threshold_decision_record | weekly |
| education | risk_register; model_card; data_lineage; incident_log; threshold_decision_record | biweekly |
| elections | risk_register; model_card; data_lineage; incident_log; threshold_decision_record | biweekly |
| autonomy | risk_register; model_card; data_lineage; incident_log; threshold_decision_record | biweekly |
| cybersecurity | risk_register; model_card; data_lineage; incident_log; threshold_decision_record | biweekly |
| hiring_hr | risk_register; model_card; data_lineage; incident_log; threshold_decision_record | biweekly |
| biometric_id | risk_register; model_card; data_lineage; incident_log; threshold_decision_record | weekly |
| autonomous_vehicles | risk_register; model_card; data_lineage; incident_log; threshold_decision_record | weekly |

## Standards Mapping

| control_area | baseline_standard | evidence |
|---|---|---|
| risk_management | NIST AI RMF (Map/Measure/Manage) | risk register + mitigation signoff |
| lifecycle_governance | ISO/IEC 42001 | change-control log + internal audit trail |
| domain_risk_analysis | ISO/IEC 23894 | hazard/failure mode table + residual risk memo |
| privacy_data_controls | GDPR principles + OECD AI principles | DPIA + retention policy + access logs |
| high_risk_deployment | EU AI Act (high-risk obligations) | conformity checklist + human oversight playbook |

## Compliance Workflow

1. Ingest data and run pre-deployment quality/fairness checks.
2. Calibrate model probabilities and record calibration bounds.
3. Select threshold using documented Neyman-Pearson constraints by domain.
4. Run human override drills and log autonomy/regret outcomes.
5. Produce release packet (model card, audit artifacts, approvals).
6. Monitor incidents, drift, and trigger rollback when controls fail.

