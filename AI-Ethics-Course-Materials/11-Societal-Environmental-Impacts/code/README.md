# Code Folder

This folder contains the notebook and deterministic artifact generation for the Topic 11 project.

## Contents

- `AI_at_Scale_Advanced_Research_Notebook.ipynb`: exploratory notebook.
- `generate_artifacts.py`: reproducible script that creates synthetic data, figures, and LaTeX tables.
- `requirements.txt`: Python dependencies.
- `data/panel_country_year.csv`: generated country-year panel.
- `outputs/figures/`: report-ready figures.
- `outputs/tables/`: LaTeX table fragments.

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
