# Code Folder

This folder contains the advanced research notebook and a deterministic artifact generator for the Topic 11 project.

## Contents
- `AI_at_Scale_Advanced_Research_Notebook.ipynb`
  - Research grade notebook with macro, labor, inequality, geopolitics, and ecology modules.
- `generate_artifacts.py`
  - Deterministic script that creates synthetic data, figures, and LaTeX table fragments.
- `requirements.txt` - Python dependencies.
- `data/panel_country_year.csv` - generated country year panel.
- `outputs/figures/` - report ready figures.
- `outputs/tables/` - LaTeX table fragments.

## Run
From repository root:
```bash
make setup
make artifacts
```

Or directly:
```bash
python3 code/generate_artifacts.py
```

The script is deterministic (fixed seed) so outputs are stable across runs.

## Notebook outlines

### `AI_at_Scale_Advanced_Research_Notebook.ipynb`
Sections:
- `AI at Scale - Advanced Research Notebook (NeurIPS / ICLR / ICML-ready blueprint)`
- `0) Paper-first workflow (how to use)`
- `What "top-tier novelty" usually means`
- `1) Reproducibility & configuration`
- `1.1 Helpers (plots, checks, LaTeX export)`
- `2) Data blueprint + synthetic generator (for end-to-end testing)`
- `3) Macro module: multi-sector CES with AI as labor-augmenting technology`
- `3.1 Macro sensitivity analysis (reviewer requirement)`
- `4) Labor module: exposure + career ladder disruption (entry-level bottleneck)`
- `5) Inequality module: Gini/Theil + counterfactual wage shifts`
- `6) Geopolitics module: compute-stack risk (concentration + chokepoints)`
- `7) Ecology module: inference footprint (energy, carbon, water) + sensitivity`
- `8) Identification blueprint (template): DiD skeleton (use with real panel data)`
- `9) Novel research candidates (pick ONE)`
- `9.1 Compute-Constrained Diffusion Optimization (CCDO) - method contribution`
- `10) Robustness suite demo: bootstrap confidence intervals for CLI`
- `11) Export to LaTeX fragments (tables/figures)`
- `12) Submission checklist (what reviewers expect)`
