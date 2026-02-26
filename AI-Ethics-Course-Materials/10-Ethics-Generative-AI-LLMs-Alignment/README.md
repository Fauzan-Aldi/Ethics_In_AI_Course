# AI at Scale: Ethics, Alignment, and Governance

This topic is a complete, reproducible mini project on the macroeconomic, labor, geopolitical, and ecological impacts of AI adoption at scale. It converts qualitative claims into measurable variables and produces a report with reproducible figures.

## Project goals
- Build a transparent analytics workflow for AI at scale claims
- Generate reproducible figures from a notebook pipeline
- Deliver a clean IEEE style report linked to notebook outputs
- Keep the folder structure explicit and maintainable

## Structure
```
.
  README.md
  Makefile
  code/
    AI_at_Scale_Assignment.ipynb
    requirements.txt
    data/
    src/
    outputs/
  report/
    AI_at_Scale_Report.tex
    AI_at_Scale_Report.pdf
    archive/
  scripts/
```

## Where to start
1. Read the report: `report/AI_at_Scale_Report.pdf`.
2. Open the notebook: `code/AI_at_Scale_Assignment.ipynb`.
3. Rebuild figures and report if you change the analysis.

## Quick start
```bash
make setup
make notebook
make report
make check
```

## Notes
- Figures are written to `code/outputs/figures/` and included in the report via `\graphicspath`.
- The `scripts/` folder contains reproducibility and QA helpers.
