# Code Folder

This folder contains the notebook workflow and generated artifacts used by the report.

## Contents

- `AI_at_Scale_Assignment.ipynb`: main analysis notebook.
- `requirements.txt`: Python dependencies for notebook execution.
- `data/panel_country_year.csv`: country-year panel used by the notebook.
- `outputs/figures/`: report-ready figures exported from notebook cells.

## Run

From repository root:

```bash
python3 -m pip install -r code/requirements.txt
cd code
jupyter notebook AI_at_Scale_Assignment.ipynb
```

The notebook writes figure outputs to `code/outputs/figures/`, which are consumed by the IEEE report.
