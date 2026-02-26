# Report

IEEE report sources, generated figures, and archived legacy reports for Topic 02 live here.

## Structure
- `src/` - LaTeX source for the IEEE report
- `figures/` - plots extracted from the solution notebook
- `build/` - compiled PDF output
- `archive/` - legacy PDFs and LaTeX sources

## Canonical output
- `build/AI_Ethics_PartII_IEEE.pdf`

## Build
1. Extract figures from the solution notebook (no execution):
```bash
python3 ../code/scripts/extract_notebook_outputs.py
```

2. Compile the IEEE report:
```bash
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build src/AI_Ethics_PartII_IEEE.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build src/AI_Ethics_PartII_IEEE.tex
```

If references are missing, add a `bibtex` pass between the two `pdflatex` runs.
