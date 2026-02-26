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

## Notebook outlines

### `AI_at_Scale_Assignment.ipynb`
Sections:
- `AI at Scale: Macroeconomic, Geopolitical, and Ecological Impacts - Full Notebook Assignment`
- `Learning objectives`
- `Deliverables`
- `Grading (100 points)`
- `Background (condensed from provided text)`
- `Part A - Data acquisition & reproducibility (15 pts)`
- `A1. Build (or load) the core panel dataset`
- `A3. EDA: global trends (required plots)`
- `Part B - Labor exposure & employment signals (20 pts)`
- `B1. Create an occupation-level dataset`
- `B2. Build an 'entry-level shock' indicator`
- `Part C - Inequality channels (20 pts)`
- `C1. Within-country inequality vs AI adoption`
- `C2. Global inequality decomposition`
- `C3. Demographic exposure (women, mid-educated) - proxy exercise`
- `Part D - Compute concentration & geopolitical risk (15 pts)`
- `Part E - Energy and carbon footprint (15 pts)`
- `Part F - Integrated scenario simulator & policy stress tests (15 pts)`
- `Stretch goals (optional + up to 10% bonus)`
- `References (from your provided list)`
- `Part G-H-I - Extended analysis outputs for expanded report`
- `Part J - Readiness & Institutional Capacity Indices`
- `Part K - Value Flow & Benefit Capture`
- `Part L - Uncertainty & Shock Analysis`
- `Part M - Risk Register & Governance Coverage`
