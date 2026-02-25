# 02-Philosophical-Foundations

**Topic description:** Consequentialism, deontology, virtue ethics; trolley problem; alignment problem

## Structure

This folder contains topic-specific material organized as follows:

- `code/` – notebooks and helper scripts for assignments and experiments
- `report/` – IEEE report sources, figures, build outputs, and archived legacy reports

## Usage

Run notebooks interactively from `code/`. To build the IEEE report:

1. Extract figures from the solution notebook (no execution):
   - `python3 code/scripts/extract_notebook_outputs.py`
2. Compile the IEEE report (run twice):
   - `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=report/build report/src/AI_Ethics_PartII_IEEE.tex`

## Notes

See the repository root README for general course information, build commands, and contribution guidelines.


## Contents

### Code directory
- `code/notebooks/AI_Ethics_Assignment_PartII_Alignment_solution.ipynb`
- `code/notebooks/AI_Ethics_Assignment_PartII_Alignment_student.ipynb`
- `code/scripts/extract_notebook_outputs.py`
- `code/requirements.txt`

### Report directory
- `report/src/AI_Ethics_PartII_IEEE.tex`
- `report/figures/` (generated plots)
- `report/build/AI_Ethics_PartII_IEEE.pdf`
- `report/archive/` (legacy PDFs and LaTeX sources)
