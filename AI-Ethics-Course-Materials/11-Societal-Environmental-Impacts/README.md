# 11-Societal-Environmental-Impacts

This topic is the advanced research counterpart to AI at Scale. It provides a canonical IEEE report plus a deterministic artifact generator and research grade notebook templates.

## What this project covers
- Macroeconomic productivity and GDP scenarios
- Labor exposure and entry level disruption
- Inequality channels (Gini and Theil)
- Geopolitics and compute concentration
- Environmental impacts (energy, carbon, water)
- Evidence quality rubrics and scenario stress testing

## Project structure
```
.
  README.md
  Makefile
  code/
    AI_at_Scale_Advanced_Research_Notebook.ipynb
    generate_artifacts.py
    data/
    outputs/
  report/
    AI_at_Scale_Report.tex
    AI_at_Scale_Report.pdf
    appendices/
    archive/
  scripts/
```

## Commands
- `make setup` - install Python dependencies
- `make artifacts` - generate deterministic data, figures, and tables
- `make report` - build canonical IEEE report PDF
- `make check` - validate completeness and structure
- `make all` - run artifacts, report, and check

## Notes
- The canonical report is enforced to be at least 20 pages and includes structured learning appendices.
- Archive files preserve earlier reports for reference.
