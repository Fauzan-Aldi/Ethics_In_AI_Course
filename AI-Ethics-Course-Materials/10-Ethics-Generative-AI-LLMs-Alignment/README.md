# AI at Scale: Ethics, Alignment, and Governance

This repository contains a complete, reproducible mini-project for analyzing the macroeconomic, labor, geopolitical, and ecological impacts of AI adoption. It includes a runnable notebook pipeline, generated figures, and an IEEE-format report.

## Project goals

- Build a transparent analytics workflow for AI-at-scale claims.
- Produce reproducible figures from data and simulation logic.
- Deliver a clean IEEE-style technical report linked to notebook outputs.
- Keep folder structure explicit and maintainable.

## Clean repository structure

```text
.
|-- README.md
|-- Makefile
|-- .gitignore
|-- code/
|   |-- README.md
|   |-- AI_at_Scale_Assignment.ipynb
|   |-- requirements.txt
|   |-- data/
|   |   `-- panel_country_year.csv
|   `-- outputs/
|       `-- figures/
|-- report/
|   |-- README.md
|   |-- AI_at_Scale_Report.tex
|   |-- AI_at_Scale_Report.pdf
|   `-- archive/
|       `-- generative_ai_alignment_methods_harms_governance.pdf
`-- scripts/
    |-- build_report.sh
    `-- check_repo.sh
```

## Quick start

1. Install dependencies:

```bash
make setup
```

2. Run the notebook in `code/` to regenerate data/figures if needed.

3. Build the IEEE report:

```bash
make report
```

4. Run project checks:

```bash
make check
```

## Reproducibility workflow

1. Generate or refresh analysis outputs in `code/outputs/figures/`.
2. Build report from `report/AI_at_Scale_Report.tex`.
3. Verify that all expected figures exist and are referenced.
4. Keep archived report variants in `report/archive/` only.

## Notes

- The report source is configured for IEEE (`IEEEtran`) format.
- Figure inclusion uses `../code/outputs/figures/` through `\\graphicspath` in LaTeX.
- `scripts/check_repo.sh` enforces minimal completeness and structure consistency.
