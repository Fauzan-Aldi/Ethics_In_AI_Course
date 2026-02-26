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
    - `calibration.py` calibration error and binning
    - `shift.py` dataset shift utilities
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
