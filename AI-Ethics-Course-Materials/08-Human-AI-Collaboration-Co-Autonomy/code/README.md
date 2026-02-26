# Code Directory

This directory is split into reproducible notebooks, canonical artifacts, reusable Python utilities, and executable code contracts.

## Active Notebooks

- `notebooks/human_ai/human_ai_interaction_paperready_v4.ipynb` canonical executable notebook
- `notebooks/human_ai/human_ai_interaction_assignment.ipynb` assignment notebook
- `notebooks/human_ai/human_ai_interaction_advanced_conferencegrade_v3.ipynb` advanced notebook
- `notebooks/human_ai/human_ai_interaction_advanced_conferencegrade_v3_bundle.ipynb` legacy bundle variant kept active

## Canonical Artifact Contract

Canonical notebook outputs are stored under:

- `artifacts/human_ai/canonical/`

Required files:

- `main_results.csv`
- `main_results.tex`
- `gaming_results.csv`
- `gaming_results.tex`
- `harm_vs_ctr.png`
- `harm_vs_wellbeingauc.png`
- `gamed_harm_vs_ctr.png`
- `gamed_harm_vs_wellbeingauc.png`
- `run/human_ai_interaction_paperready_v4.executed.ipynb`

Additional code-generated analysis outputs:

- `analysis/domain_case_studies_summary.csv`
- `analysis/metric_worked_examples.csv`
- `analysis/threshold_selection_examples.csv`
- `analysis/pac_bayes_examples.csv`
- `analysis/domain_governance_checklist.md`

## Python Toolkit (`src/human_ai_toolkit`)

- `metrics.py`: CTR/harm, confusion metrics, calibration error, calibration bounds, expected cost
- `thresholds.py`: threshold sweeps, objective-based thresholding, Neyman-Pearson constrained thresholding
- `pac_bayes.py`: Bernoulli KL, McAllester and Seeger-style PAC-Bayes bounds
- `case_studies.py`: domain modules and quantitative evaluation for healthcare, education, elections, autonomy, cybersecurity, hiring/HR, biometric ID, and autonomous vehicles
- `contracts.py`: canonical paths and required-file contracts used by tools

## Code Tools (`tools/`)

- `run_worked_examples.py`: generates quantitative worked examples and domain case-study tables
- `generate_notebook_walkthrough.py`: generates full code-level walkthrough markdown files for each notebook cell
- `check_notebook_contract.py`: validates canonical notebook structure and execution contract
- `check_canonical_artifacts.py`: validates canonical outputs and generated analysis artifacts

## Generated Walkthrough Docs

- `docs/notebooks/index.md`
- `docs/notebooks/*_cell_walkthrough.md`

These files map each notebook cell to a code-level summary for learning and review.

## Tests

Unit tests live under `tests/` and cover metrics, thresholding, PAC-Bayes math, and case-study integrity.

Run tests:

```bash
PYTHONPATH=code/src python3 -m unittest discover -s code/tests -p 'test_*.py'
```

## Build and Check Entry Points

- `make notebook`: execute canonical notebook, sync canonical artifacts, build worked examples, and regenerate notebook walkthrough docs
- `make code_artifacts`: regenerate only code-generated analysis and walkthrough outputs
- `make code_check`: run notebook/artifact contract checks plus unit tests

## Requirements

- `requirements/base.txt`
- `requirements/advanced.txt`

## Archive

- `archive/duplicates/` duplicate snapshots
- `archive/legacy_bundles/` moved bundle folders
- `archive/manifest.csv` full move manifest
