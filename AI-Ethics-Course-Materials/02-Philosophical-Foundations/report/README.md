# Report

IEEE report sources, figures, and build outputs live here.

## Layout
- `src/` – LaTeX sources (IEEE format)
- `figures/` – generated plots extracted from the solution notebook
- `build/` – compiled PDFs
- `archive/` – legacy PDFs and LaTeX sources

## Build
1. Extract figures:
   - `python3 ../code/scripts/extract_notebook_outputs.py`
2. Compile (run twice):
   - `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build src/AI_Ethics_PartII_IEEE.tex`
