# Report

This folder contains the IEEE report source and archived long form fairness reports.

## Structure
- `ieee/` - IEEE report source (`main.tex`) and build artifacts
- `archive/` - long form reports and legacy LaTeX sources

## Canonical outputs
- `report/ieee/main.pdf` (IEEE format)
- `report/archive/fairness_full_report.pdf` (long form narrative)

## Build (IEEE)
```bash
cd report/ieee
make
```

If `make` is unavailable:
```bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

## Notes
The long form report is often easier to read for conceptual grounding, while the IEEE version is the canonical submission format.
