# Code

This folder contains the executable notebooks and a small, reproducible pipeline used by the report and assignment.

## What is here
- `notebooks/Foundations_AI_Failure_Assignment.ipynb`
  - The core assignment notebook. Covers socio technical framing, definitions of intelligence, COMPAS style fairness metrics, calibration, and decision trade offs.
- `notebooks/Foundations_AI_Failure_Advanced_Research_Notebook.ipynb`
  - Advanced notebook with stress tests, dataset shift, robustness, and extended analysis modules.
- `run_pipeline.py`
  - End to end pipeline that loads a COMPAS style dataset (or generates a synthetic one), trains a baseline model, computes metrics, and exports outputs.
- `src/`
  - Reusable utilities:
    - `data.py` synthetic data generator and loader
    - `metrics.py` group and overall metrics
    - `fairness.py` demographic parity and summary gaps
    - `calibration.py` calibration error and binning
    - `thresholds.py` threshold sweeps and cost-sensitive rules
    - `shift.py` dataset shift utilities
    - `monitoring.py` drift reports and rolling snapshots
    - `ranking.py` ranking metrics and exposure summaries
    - `statistics.py` bootstrap CIs and permutation tests
    - `interpretability.py` coefficients and permutation importance
    - `privacy.py` k-anonymity, l-diversity, DP histograms
    - `robustness.py` noise and label stress tests
    - `causal.py` difference-in-means and propensity weighting
    - `llm_eval.py` lightweight text evaluation helpers
    - `labeling.py` inter-annotator agreement metrics
    - `spec_gaming.py` proxy vs true objective simulation
    - `human_factors.py` human-in-the-loop summaries
    - `security.py` threat register scoring
    - `governance.py` RACI and impact templates
    - `audit.py` audit log and decision memo helpers
    - `reporting.py` CSV and model card export helpers
- `requirements.txt`
  - Python dependencies for the notebooks and pipeline.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the notebooks
```bash
cd code
jupyter lab
```

## Run the pipeline
Default (synthetic data fallback if COMPAS CSV is not provided):
```bash
python run_pipeline.py --out outputs
```

If you have a COMPAS style CSV with columns
`age`, `priors_count`, `juv_fel_count`, `two_year_recid`, `race`:
```bash
python run_pipeline.py --data /path/to/compas.csv --out outputs
```

## Outputs
The pipeline writes to `code/outputs/`:
- `group_metrics.csv`
- `overall_metrics.csv`
- `risk_coverage.csv`
- `ece_summary.csv`
- `model_card.json`
- optional plots (calibration, risk coverage, group metric bars)

These outputs are used as reference artifacts for the report.

## Experiments
Run from `code/` with `python experiments/<script>.py`. The scripts export CSV/JSON artifacts into `code/outputs/experiments/`.
Suggested sequence:
1. `python experiments/01_fairness_report.py`
2. `python experiments/02_calibration_analysis.py`
3. `python experiments/03_risk_coverage_analysis.py`
4. `python experiments/04_shift_simulation.py`
5. `python experiments/05_cost_sensitive_threshold.py`
6. `python experiments/06_model_card_export.py`
7. `python experiments/07_monitoring_snapshot.py`
8. `python experiments/08_bootstrap_ci.py`
9. `python experiments/09_subgroup_calibration.py`
10. `python experiments/10_ranking_simulation.py`
11. `python experiments/11_abstention_policy.py`
12. `python experiments/12_group_thresholds.py`
13. `python experiments/13_monitoring_dashboard.py`
14. `python experiments/14_fairness_summary.py`
15. `python experiments/15_audit_artifacts.py`
16. `python experiments/16_interpretability_analysis.py`
17. `python experiments/17_privacy_audit.py`
18. `python experiments/18_robustness_stress_test.py`
19. `python experiments/19_causal_effect_estimation.py`
20. `python experiments/20_llm_eval_demo.py`
21. `python experiments/21_label_quality.py`
22. `python experiments/22_spec_gaming_simulation.py`
23. `python experiments/23_human_factors_metrics.py`
24. `python experiments/24_security_threat_register.py`
25. `python experiments/25_governance_templates.py`

## Notebook outlines

### `notebooks/Foundations_AI_Failure_Advanced_Research_Notebook.ipynb`
Sections:
- `Advanced Research Notebook: Socio-Technical AI Failure`
- `0) Setup`
- `1) Data: COMPAS if available, else synthetic fallback`
- `1.1 Modeling table + features`
- `2) Preprocessing + models`
- `4) Advanced modules (fairness, calibration, conformal, shift, robustness, poisoning, SHAP, slices, SFE)`

### `notebooks/Foundations_AI_Failure_Assignment.ipynb`
Sections:
- `Assignment: Foundations of Intelligence, Computation, and AI - Failure as a Socio-Technical System`
- `Learning objectives`
- `Submission rules`
- `Grading (100 points)`
- `Part 1 - AI as a socio-technical system (10 points)`
- `Task 1.1 (Conceptual, short)`
- `Task 1.2 (Sociotechnical decomposition)`
- `Part 2 - Definitions of intelligence and the boundary of AI (10 points)`
- `Task 2.1 (Compare paradigms)`
- `Task 2.2 (Boundary conditions)`
- `Part 3 - Computation, information, and "real cognition" (10 points)`
- `Task 3.1 (Computation vs information)`
- `Task 3.2 (Chinese Room + Symbol grounding)`
- `Part 4 - Case study: COMPAS fairness metrics and trade-offs (25 points)`
- `What you must do`
- `Task 4.0 - Data loading`
- `Task 4.1 - Preprocess and define modeling table`
- `Task 4.2 - Train baseline model`
- `Task 4.3 - Group metrics at a fixed threshold`
- `Task 4.4 - Calibration (overall and by group)`
- `Task 4.5 - Demonstrate a fairness trade-off via thresholding`
- `Task 4.6 - Short interpretation (required)`
- `Part 5 - Epistemic reliability and selective prediction (15 points)`
- `Task 5.3 - Policy and governance write-up`
- `Part 6 - Generalization failure and underspecification (15 points)`
- `Two mini-experiments (do both)`
- `6A. Distribution shift (8 pts)`
- `6B. Underspecification / model multiplicity (7 pts)`
- `Task 6 - Interpretation (required)`
- `Part 7 - Specification gaming / reward hacking toy example (10 points)`
- `Scenario: The "CleanBot"`
- `Task 7 - Write-up (required)`
- `Part 8 - Mini AI Risk Assessment (NIST-style) (5 points)`
- `Risk assessment template (fill in)`
- `Bonus (+10) - Adversarial / robustness demonstration (optional)`
- `Submission checklist`
- `References`
