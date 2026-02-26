# AI at Scale: Ethics, Alignment, and Governance

This repository contains a complete, reproducible mini-project for analyzing the macroeconomic, labor, geopolitical, environmental, and alignment impacts of AI adoption at scale. It includes a runnable notebook pipeline, generated figures and tables, and a 50+ page IEEE-style report.

## Project goals

- Build a transparent analytics workflow for AI-at-scale claims.
- Produce reproducible figures and tables from synthetic data and simulation logic.
- Deliver a clean IEEE-style technical report linked to notebook outputs.
- Keep folder structure explicit and maintainable.

## Clean repository structure

```text
.
|-- README.md
|-- Makefile
|-- .gitignore
|-- LICENSE
|-- CITATION.cff
|-- CONTRIBUTING.md
|-- code/
|   |-- README.md
|   |-- AI_at_Scale_Assignment.ipynb
|   |-- requirements.txt
|   |-- data/
|   |   `-- panel_country_year.csv
|   `-- outputs/
|       |-- figures/
|       `-- tables/
|-- report/
|   |-- README.md
|   |-- AI_at_Scale_Report.tex
|   |-- AI_at_Scale_Report.pdf
|   |-- sections/
|   `-- archive/
`-- scripts/
    |-- build_report.sh
    |-- run_notebook.sh
    |-- render_pdf.sh
    `-- check_repo.sh
```

## Quick start

1. Install dependencies:

```bash
make setup
```

2. Regenerate notebook outputs (figures + tables):

```bash
make notebook
```

3. Build the IEEE report:

```bash
make report
```

4. Render the PDF to PNGs for QA:

```bash
make render
```

5. Run project checks:

```bash
make check
```

## Reproducibility workflow

1. Generate or refresh analysis outputs in `code/outputs/figures/` and `code/outputs/tables/`.
2. Build report from `report/AI_at_Scale_Report.tex`.
3. Verify that all expected figures and tables exist and are referenced.
4. Keep archived report variants in `report/archive/` only.

## Notes

- The report is in IEEE conference format (`IEEEtran`) and targets 50+ pages.
- Figures are included from `../code/outputs/figures/` via `\graphicspath`.
- Tables are included from `../code/outputs/tables/` via `\input{}`.
- `scripts/check_repo.sh` enforces completeness and page count.
