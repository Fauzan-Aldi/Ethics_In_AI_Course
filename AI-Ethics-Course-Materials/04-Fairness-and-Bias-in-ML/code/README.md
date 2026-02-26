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
