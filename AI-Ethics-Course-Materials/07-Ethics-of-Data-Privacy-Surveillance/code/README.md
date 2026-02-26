# Code Directory

This folder contains the notebooks and development artifacts for the HiringAssist accountability project.

## Notebooks
- `Accountability_Frameworks_AI_Assignment.ipynb`
  - Assignment template notebook.
- `Accountability_Frameworks_AI_Assignment_COMPLETED.ipynb`
  - Completed notebook with placeholders resolved.
- `Accountability_Stress_Testing_Advanced_Notebook.ipynb`
  - Advanced stress testing notebook with robustness, fairness, and monitoring modules.
- `Accountability_Stress_Testing_Advanced_Notebook_EXECUTABLE.ipynb`
  - Executable variant for clean runs.
- `Accountability_Stress_Testing_Advanced_Notebook_EXECUTED.ipynb`
  - Executed output notebook snapshot.

## Artifacts
- `advanced_audit_artifacts/`
  - Generated stress test metrics, monitoring snapshots, and risk files.

## Dependencies
```bash
pip install -r code/requirements.txt
```

## Notes
- Instructional notebooks may include TODO markers by design.
- Use the `*_COMPLETED.ipynb` notebook and `report/evidence/` for final, audit ready artifacts.

## Notebook outlines

### `Accountability_Frameworks_AI_Assignment.ipynb`
Sections:
- `Accountability Frameworks for AI Systems - **Full Assignment Notebook**`
- `Learning objectives`
- `Submission checklist (what you must submit)`
- `Grading rubric (100 pts)`
- `Rules`
- `0. Setup`
- `1. Scenario & System Description (High-Impact AI)`
- `Deliverable for this section`
- `2. Synthetic Dataset Generation (for the assignment)`
- `Tasks`
- `3. Part A - Risk Classification & Legal Hook Identification (10 pts)`
- `Deliverable`
- `4. Part B - Data Governance & Dataset Datasheet (10 pts)`
- `5. Part C - Model Development, Reproducibility, and Versioning (10 pts)`
- `6. Part D - Evaluation, Subgroup Analysis, and Calibration (15 pts)`
- `TODO (write here): Threshold justification`
- `7. Part E - Bias Audit & Mitigation Plan (15 pts)`
- `Required fairness analyses`
- `TODO: Mitigation`
- `8. Part F - Model Card (10 pts)`
- `9. Part G - Traceability by Design: Logging & Evidence Trail (15 pts)`
- `10. Part H - Monitoring & Drift Detection (10 pts)`
- `11. Part I - Incident Reporting & Root-Cause Analysis (5 pts)`
- `12. Part J - Algorithmic Impact Assessment (AIA / FRIA-style) (15 pts)`
- `13. Part K - Robustness & Red-Teaming Exercises (10 pts)`
- `14. Part L - Compliance Mapping Table (5 pts)`
- `15. Part M - Governance: RACI + Audit Plan + Board Oversight (5 pts)`
- `16. Part N - Evidence Pack Export (Required)`
- `Task`
- `17. Reflection Questions (write answers in markdown) (Bonus up to +5 pts)`

### `Accountability_Frameworks_AI_Assignment_COMPLETED.ipynb`
Sections:
- `Accountability Frameworks for AI Systems - **Full Assignment Notebook**`
- `Learning objectives`
- `Submission checklist (what you must submit)`
- `Grading rubric (100 pts)`
- `Rules`
- `0. Setup`
- `1. Scenario & System Description (High-Impact AI)`
- `Deliverable for this section`
- `2. Synthetic Dataset Generation (for the assignment)`
- `Tasks`
- `3. Part A - Risk Classification & Legal Hook Identification (10 pts)`
- `Deliverable`
- `4. Part B - Data Governance & Dataset Datasheet (10 pts)`
- `5. Part C - Model Development, Reproducibility, and Versioning (10 pts)`
- `6. Part D - Evaluation, Subgroup Analysis, and Calibration (15 pts)`
- `completed (write here): Threshold justification`
- `7. Part E - Bias Audit & Mitigation Plan (15 pts)`
- `Required fairness analyses`
- `Mitigation`
- `8. Part F - Model Card (10 pts)`
- `9. Part G - Traceability by Design: Logging & Evidence Trail (15 pts)`
- `10. Part H - Monitoring & Drift Detection (10 pts)`
- `11. Part I - Incident Reporting & Root-Cause Analysis (5 pts)`
- `12. Part J - Algorithmic Impact Assessment (AIA / FRIA-style) (15 pts)`
- `13. Part K - Robustness & Red-Teaming Exercises (10 pts)`
- `14. Part L - Compliance Mapping Table (5 pts)`
- `15. Part M - Governance: RACI + Audit Plan + Board Oversight (5 pts)`
- `16. Part N - Evidence Pack Export (Required)`
- `Task`
- `17. Reflection Questions (write answers in markdown) (Bonus up to +5 pts)`

### `Accountability_Stress_Testing_Advanced_Notebook.ipynb`
Sections:
- `Accountability Stress Testing for High-Impact ML Systems - **Advanced Research Notebook**`
- `0) Setup`
- `1) Data generating process (DGP)`
- `2) Train/val/test splits and preprocessing`
- `3) Core metric suite (accuracy, ranking, calibration, fairness)`
- `4) Train baseline model + initial audit`
- `5) Mitigation: reweighing + group-specific thresholding (EO-inspired)`
- `6) Stress-test suite (robustness + fairness under failure modes)`
- `7) Novel metric: AST Score (Accountability Stress Test Score)`
- `8) Uncertainty + selective prediction (conformal sets + abstention)`
- `9) Monitoring simulation (drift detection + trigger policy)`
- `10) Counterfactual recourse + fairness of recourse`
- `11) Explainability reliability: permutation importance stability`
- `12) Security probe: toy membership inference (MIA)`
- `13) "DP-like" output perturbation (illustrative) + utility/fairness trade-off`
- `14) Artifact export: model card + AIA JSON + evidence pack`
- `15) Research directions & "novelty knobs" (what to do next)`

### `Accountability_Stress_Testing_Advanced_Notebook_EXECUTABLE.ipynb`
Sections:
- `Accountability Stress Testing for High-Impact ML Systems - **Advanced Research Notebook**`
- `0) Setup`
- `1) Data generating process (DGP)`
- `2) Train/val/test splits and preprocessing`
- `3) Core metric suite (accuracy, ranking, calibration, fairness)`
- `4) Train baseline model + initial audit`
- `5) Mitigation: reweighing + group-specific thresholding (EO-inspired)`
- `6) Stress-test suite (robustness + fairness under failure modes)`
- `7) Novel metric: AST Score (Accountability Stress Test Score)`
- `8) Uncertainty + selective prediction (conformal sets + abstention)`
- `9) Monitoring simulation (drift detection + trigger policy)`
- `10) Counterfactual recourse + fairness of recourse`
- `11) Explainability reliability: permutation importance stability`
- `12) Security probe: toy membership inference (MIA)`
- `13) "DP-like" output perturbation (illustrative) + utility/fairness trade-off`
- `14) Artifact export: model card + AIA JSON + evidence pack`
- `15) Research directions & "novelty knobs" (what to do next)`

### `Accountability_Stress_Testing_Advanced_Notebook_EXECUTED.ipynb`
Sections:
- `Accountability Stress Testing for High-Impact ML Systems - **Advanced Research Notebook**`
- `0) Setup`
- `1) Data generating process (DGP)`
- `2) Train/val/test splits and preprocessing`
- `3) Core metric suite (accuracy, ranking, calibration, fairness)`
- `4) Train baseline model + initial audit`
- `5) Mitigation: reweighing + group-specific thresholding (EO-inspired)`
- `6) Stress-test suite (robustness + fairness under failure modes)`
- `7) Novel metric: AST Score (Accountability Stress Test Score)`
- `8) Uncertainty + selective prediction (conformal sets + abstention)`
- `9) Monitoring simulation (drift detection + trigger policy)`
- `10) Counterfactual recourse + fairness of recourse`
- `11) Explainability reliability: permutation importance stability`
- `12) Security probe: toy membership inference (MIA)`
- `13) "DP-like" output perturbation (illustrative) + utility/fairness trade-off`
- `14) Artifact export: model card + AIA JSON + evidence pack`
- `15) Research directions & "novelty knobs" (what to do next)`
