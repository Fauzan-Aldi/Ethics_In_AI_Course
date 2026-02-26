# Code Directory

This directory is organized for reproducible notebook execution, artifact validation, and research grade reporting.

## Active notebooks
- `notebooks/human_ai/human_ai_interaction_paperready_v4.ipynb`
  - Canonical research notebook used for the IEEE report.
- `notebooks/human_ai/human_ai_interaction_assignment.ipynb`
  - Assignment notebook with graded tasks and write ups.
- `notebooks/human_ai/human_ai_interaction_advanced_conferencegrade_v3.ipynb`
  - Advanced research notebook with extended experiments.
- `notebooks/human_ai/human_ai_interaction_advanced_conferencegrade_v3_bundle.ipynb`
  - Bundle variant kept for compatibility.

## Canonical artifact contract
Canonical notebook outputs are stored under:
- `artifacts/human_ai/canonical/`

Required files include:
- `main_results.csv` and `.tex`
- `gaming_results.csv` and `.tex`
- `harm_vs_ctr.png`, `harm_vs_wellbeingauc.png`
- `gamed_harm_vs_ctr.png`, `gamed_harm_vs_wellbeingauc.png`
- `run/human_ai_interaction_paperready_v4.executed.ipynb`

Additional analysis outputs live in:
- `artifacts/human_ai/canonical/analysis/`

## Toolkit (`src/human_ai_toolkit`)
- `metrics.py` - engagement, harm, calibration, expected cost metrics
- `thresholds.py` - threshold sweeps and constrained selection
- `pac_bayes.py` - PAC Bayes bounds used in reports
- `case_studies.py` - domain modules and evaluation templates
- `contracts.py` - canonical paths and required file contracts

## Tools and tests
- `code/tools/` contains validators and generators. See `code/tools/README.md`.
- `code/tests/` contains unit tests for metrics and contracts.

Run tests:
```bash
PYTHONPATH=code/src python3 -m unittest discover -s code/tests -p 'test_*.py'
```

## Requirements
- `requirements/base.txt`
- `requirements/advanced.txt`

## Build entry points
- `make notebook` - execute canonical notebook and regenerate artifacts
- `make code_artifacts` - regenerate analysis outputs and walkthrough docs
- `make code_check` - run contract checks and unit tests
