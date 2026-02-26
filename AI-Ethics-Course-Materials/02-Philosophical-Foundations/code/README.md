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

## Notebook outlines

### `notebooks/AI_Ethics_Assignment_PartII_Alignment_solution.ipynb`
Sections:
- `AI Ethics - Normative Ethics as Decision Architectures & The Alignment Problem (Assignment Notebook)`
- `Submission checklist`
- `Part A - Setup`
- `Part B - The Toy World: `MoralGrid``
- `Part C - Reward Models (Normative Translations)`
- `Part D - Core Algorithm: Tabular Q-learning`
- `Part E - Experiment 1: Consequentialist optimization vs Proxy optimization`
- `Written answers (E1)`
- `Part F - Experiment 2: Deontology as constraints (shielding)`
- `Written answers (F)`
- `Part G - Virtue ethics as learning stable dispositions (imitation)`
- `Distribution shift test`
- `Written answers (G)`
- `Part H - Moral uncertainty: hedging across normative models`
- `Written answers (H)`
- `Part I - Value pluralism as multi-objective optimization`
- `Written answers (I)`
- `Part J - Alignment concepts: outer vs inner (goal misgeneralization toy)`
- `Setup`
- `Written answers (J)`
- `Part K - Corrigibility / Off-switch incentives (toy)`
- `Written answers (K)`
- `Part L - Applied mini-cases (short essays)`
- `Essay 1`
- `Essay 2`
- `Part M - Final reflection (required)`
- `Grading rubric (suggested)`

### `notebooks/AI_Ethics_Assignment_PartII_Alignment_student.ipynb`
Sections:
- `AI Ethics - Normative Ethics as Decision Architectures & The Alignment Problem (Assignment Notebook)`
- `Submission checklist`
- `Part A - Setup`
- `Part B - The Toy World: `MoralGrid``
- `Part C - Reward Models (Normative Translations)`
- `Part D - Core Algorithm: Tabular Q-learning`
- `Part E - Experiment 1: Consequentialist optimization vs Proxy optimization`
- `Written answers (E1)`
- `Part F - Experiment 2: Deontology as constraints (shielding)`
- `Written answers (F)`
- `Part G - Virtue ethics as learning stable dispositions (imitation)`
- `Distribution shift test`
- `Written answers (G)`
- `Part H - Moral uncertainty: hedging across normative models`
- `Written answers (H)`
- `Part I - Value pluralism as multi-objective optimization`
- `Written answers (I)`
- `Part J - Alignment concepts: outer vs inner (goal misgeneralization toy)`
- `Setup`
- `Written answers (J)`
- `Part K - Corrigibility / Off-switch incentives (toy)`
- `Written answers (K)`
- `Part L - Applied mini-cases (short essays)`
- `Essay 1`
- `Essay 2`
- `Part M - Final reflection (required)`
- `Grading rubric (suggested)`
