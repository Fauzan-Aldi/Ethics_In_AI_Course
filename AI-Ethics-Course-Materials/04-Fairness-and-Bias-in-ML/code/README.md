# Code

This folder contains the assignment notebook and two advanced research notebooks for fairness analysis.

## Notebooks
- `fairness_bias_structural_inequality_assignment.ipynb`
  - Core assignment: compute fairness metrics, analyze base rates, and write a governance focused analysis.
- `fairness_advanced_research_notebook.ipynb`
  - Research grade notebook with subgroup auditing, causal stress testing, multi calibration, fairness regularization, and dynamic feedback.
- `fairness_advanced_research_notebook_LONGPLUS.ipynb`
  - Extended version with additional experiments and appendix material.

## Dependencies
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Outputs
Advanced notebooks write plots, tables, and JSON or CSV artifacts to:
- `code/fairness_advanced_artifacts/`

These artifacts are generated at runtime and are safe to delete.

## Run
```bash
jupyter lab
```

## Notebook outlines

### `fairness_advanced_research_notebook.ipynb`
Sections:
- `Advanced Fairness Research Notebook`
- `Subgroup Auditing - Causal Stress Testing - Conformal Guarantees - Dynamic Feedback`
- `What's inside`
- `Suggested "novel contribution" directions (choose 1-2 to push into a paper)`
- `1. Synthetic causal dataset generator (SCM)`
- `Train/test split + "observed label" training set`
- `2. Metrics suite`
- `3. Model zoo (baseline models)`
- `4. Threshold sweeps and Pareto frontiers`
- `5. Subgroup auditing: discovering "fairness gerrymanders"`
- `6. Multi-calibration style post-processing`
- `7. Torch logistic model with fairness regularizers (in-processing)`
- `8. Causal fairness audits (counterfactual stress tests)`
- `9. Stress testing under bias + shift mechanisms`
- `10. Conformal prediction with groupwise coverage`
- `11. Dynamic feedback loop simulation (long-run fairness)`
- `12. Export artifacts (CSV/LaTeX/JSON)`
- `13. Paper checklist guidance`

### `fairness_advanced_research_notebook_LONGPLUS.ipynb`
Sections:
- `Advanced Fairness Research Notebook`
- `Subgroup Auditing - Causal Stress Testing - Conformal Guarantees - Dynamic Feedback`
- `What's inside`
- `Suggested "novel contribution" directions (choose 1-2 to push into a paper)`
- `1. Synthetic causal dataset generator (SCM)`
- `Train/test split + "observed label" training set`
- `2. Metrics suite`
- `3. Model zoo (baseline models)`
- `4. Threshold sweeps and Pareto frontiers`
- `5. Subgroup auditing: discovering "fairness gerrymanders"`
- `6. Multi-calibration style post-processing`
- `7. Torch logistic model with fairness regularizers (in-processing)`
- `8. Causal fairness audits (counterfactual stress tests)`
- `9. Stress testing under bias + shift mechanisms`
- `10. Conformal prediction with groupwise coverage`
- `11. Dynamic feedback loop simulation (long-run fairness)`
- `12. Export artifacts (CSV/LaTeX/JSON)`
- `13. Paper checklist guidance`
- `Extended topics (research-grade add-ons)`
- `E1. Intersectional + worst-subgroup metrics`
- `E2. Ranking / Top-k fairness (selection systems)`
- `E3. Utility-aware fairness (cost-sensitive framing)`
- `E4. Proxy leakage audit + adversarial debiasing scaffold`
- `E5. Stricter counterfactual fairness using stored latents (optional)`
- `E6. Fairness when A is missing/noisy (realistic auditing constraint)`
- `E7. Novel idea prototype: Audited worst-subgroup conformal`
- `E8. Statistical testing: bootstrap CIs for fairness gaps`
- `E9. Export extended artifacts`
- `Appendix: Paper-ready experiment plan`
- `A. Baselines reviewers expect`
- `B. Datasets reviewers expect (at least 2-4)`
- `C. What to report (minimum)`
- `D. "NeurIPS-style" ablation matrix (example)`
- `Appendix: Optional installs (if running locally)`
- `Appendix: Reproducible runner skeleton (CLI-friendly)`

### `fairness_bias_structural_inequality_assignment.ipynb`
Sections:
- `Assignment: Fairness, Bias, and Structural Inequality in Algorithmic Systems`
- `Overview`
- `What to submit`
- `Rules`
- `Learning objectives`
- `0. Setup`
- `1. Data`
- `Protected attribute`
- `Outcome`
- `Prediction`
- `Option B (optional): Real dataset`
- `2. Exploratory analysis and base rates`
- `3. Train a baseline risk model`
- `4. Implement fairness metrics`
- `4.1 Independence family`
- `4.2 Separation family`
- `4.3 Sufficiency family`
- `5. Evaluate baseline fairness at a fixed threshold`
- `6. Calibration by group`
- `7. Threshold trade-offs and the prediction/decision distinction`
- `Task 7.1`
- `Task 7.2`
- `Questions`
- `8. Post-processing for separation constraints (Equalized Odds / Equal Opportunity)`
- `Task 8.1: Equal Opportunity post-processing`
- `Task 8.2: Equalized Odds post-processing`
- `Deliverables`
- `9. Empirical impossibility: calibration vs error-rate parity under different base rates`
- `Task 9.1`
- `Task 9.2 (simulation)`
- `10. Bias as a pipeline-level phenomenon`
- `Task 10.1: Measurement bias stress test`
- `Task 10.2: Label bias stress test`
- `Task 10.3: Selective labels (deployment bias)`
- `11. Governance artifacts: Model Card, Datasheet, and Impact Assessment`
- `11.1 Model Card (required)`
- `11.2 Datasheet for dataset (required)`
- `11.3 Impact Assessment (required)`
- `Model Card (fill in)`
- `Datasheet (fill in)`
- `Impact Assessment (fill in)`
- `12. Memo template (submit separately as PDF)`
- `13. Grading rubric (example)`
