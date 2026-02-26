# Code Folder

This folder contains the notebook workflow and generated artifacts used by the report.

## Contents
- `AI_at_Scale_Assignment.ipynb` - main analysis notebook
- `requirements.txt` - Python dependencies
- `data/panel_country_year.csv` - country year panel used by the notebook
- `src/` - reusable analysis utilities (indices, simulations, governance, plotting)
- `outputs/figures/` - report ready figures exported from notebook cells
- `outputs/tables/` - LaTeX tables exported from notebook cells

## Run
From repository root:
```bash
python3 -m pip install -r code/requirements.txt
make notebook
```

The notebook writes outputs to `code/outputs/figures/` and `code/outputs/tables/`, which are consumed by the IEEE report.
