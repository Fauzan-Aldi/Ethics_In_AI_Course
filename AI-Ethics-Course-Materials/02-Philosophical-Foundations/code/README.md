# Code

This directory contains the MoralGrid alignment notebooks and utilities used by the report.

## Contents
- `notebooks/AI_Ethics_Assignment_PartII_Alignment_student.ipynb`
  - Student facing assignment notebook.
- `notebooks/AI_Ethics_Assignment_PartII_Alignment_solution.ipynb`
  - Filled solution with outputs that are used to generate report figures.
- `scripts/extract_notebook_outputs.py`
  - Extracts stored PNG outputs from the solution notebook and writes them to `report/figures/` without executing the notebook.
- `requirements.txt`
  - Python dependencies.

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

## Generate report figures
This reads stored outputs from the solution notebook and writes deterministic files into `report/figures/`:
```bash
python3 scripts/extract_notebook_outputs.py
```

No notebook execution is required for this step.
