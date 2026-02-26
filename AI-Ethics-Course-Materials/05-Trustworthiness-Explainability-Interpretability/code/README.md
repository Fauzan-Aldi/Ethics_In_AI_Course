# Code

This folder contains the explainability assignment notebook and two advanced research notebooks.

## Notebooks
- `xai_epistemic_foundations_assignment.ipynb`
  - Full assignment workflow with SHAP, LIME, stability checks, and figure exports.
- `xai_epistemic_foundations_advanced_research_notebook.ipynb`
  - Advanced modules: conformal explanation sets, attribution drift, integrated gradients, causal ground truth sandbox.
- `xai_epistemic_foundations_ultra_advanced_notebook_v2.ipynb`
  - Extended version with additional research experiments.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`requirements.lock.txt` captures a full `pip freeze` snapshot for reproducibility.

## Run
```bash
jupyter lab
```

## Figure export
The assignment notebook writes all report figures to:
```
../report/figs
```
Run the final figure export cell to regenerate all plots used by the IEEE report.
