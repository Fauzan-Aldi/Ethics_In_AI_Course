# HiringAssist Evidence Pack

- System: HiringAssist
- System ID: `HA-20260222-a26b56`
- Model version: `0.1.0-20260222004600`
- Data hash: `1671ca2a6e8de8eca22cdee99f5ba845047bfebc1aea18e98f76c50698c95f47`
- Code hash: `4633279`

## Files

- `AIA.json`: Algorithmic Impact Assessment (with FRIA addendum).
- `datasheet.md`: Dataset provenance, quality, and privacy documentation.
- `model_card.md`: Intended use, limitations, risk warnings, and oversight requirements.
- `evaluation_report.md`: Overall and subgroup model performance evidence.
- `bias_audit.md`: Fairness findings pre/post mitigation and governance decision.
- `robustness_redteam.md`: Stress testing and adversarial risk analysis.
- `logging_schema.json`: Traceability schema for inference logs.
- `inference_logs.csv`: Sample synthetic inference records.
- `monitoring_report.md`: Drift outcomes, alerts, and operational playbook.
- `incident_report.md`: Completed serious incident template.
- `compliance_mapping.csv`: Obligation-to-control-to-evidence mapping.
- `governance_raci.csv`: Role ownership model for accountability tasks.
- `audit_plan.md`: Audit cadence, board reporting, and retention controls.
- `model_registry.json`: Reproducibility and model registration metadata.
- `manifest.json`: Machine-readable integrity manifest for evidence files.
- `manifest.sha256`: SHA-256 checksums for manifest verification.

## Reproducibility Notes

- Synthetic data only. Do not treat outputs as production-ready hiring logic.
- Threshold used in the baseline artifact is intentionally conservative for recall and requires calibration before any real deployment.
- Refresh integrity files with: `bash scripts/generate_evidence_manifest.sh`.
