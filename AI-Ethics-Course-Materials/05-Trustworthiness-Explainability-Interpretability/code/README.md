# Code

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`requirements.lock.txt` captures a full `pip freeze` snapshot for reproducibility.

## Run notebooks

```bash
jupyter lab
```

Open `xai_epistemic_foundations_assignment.ipynb` and run all cells.

## Figures

The assignment notebook saves all report figures to:

```
../report/figs
```

Run the final “figure export” cell to regenerate all figures used by the report.
