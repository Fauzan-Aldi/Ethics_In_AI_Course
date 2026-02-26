# Code

This folder contains notebooks and supporting assets for the topic.

## Structure
- `notebooks/` - Jupyter notebooks
- `data/` - local datasets (downloaded by notebooks)
- `outputs/` - figures, tables, and derived artifacts
- `src/` - reusable Python utilities (data, metrics, calibration, shift)
- `src/plots.py` - plotting utilities for calibration and risk-coverage
- `src/thresholds.py` - threshold sweeps and cost-sensitive selection
- `src/fairness.py` - fairness summaries and demographic parity metrics
- `src/statistics.py` - bootstrap CIs, permutation tests, and effect sizes
- `src/ranking.py` - ranking metrics and exposure summaries
- `src/monitoring.py` - drift reports and rolling window snapshots
- `src/audit.py` - audit log and decision memo helpers
- `experiments/` - runnable analysis scripts (fairness, calibration, shift)
- `run_pipeline.py` - end-to-end evaluation runner
- `requirements.txt` - Python dependencies

## Usage
1. Create and activate a Python environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Launch Jupyter from the `code/` directory with `jupyter lab`.
4. Open notebooks in `notebooks/`.
5. Run the pipeline with `python run_pipeline.py --out outputs`.
6. Disable plots with `python run_pipeline.py --no-plots` if needed.
7. Run experiment scripts from `experiments/` to generate extra reports.
8. Example experiments:
9. `python experiments/09_subgroup_calibration.py`
10. `python experiments/10_ranking_simulation.py`
11. `python experiments/11_abstention_policy.py`
12. `python experiments/12_group_thresholds.py`
13. `python experiments/13_monitoring_dashboard.py`
14. `python experiments/14_fairness_summary.py`
15. `python experiments/15_audit_artifacts.py`

Notebooks are configured to read and write data under `data/` and `outputs/`.
