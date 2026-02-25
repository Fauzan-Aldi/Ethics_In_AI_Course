# Report

This folder contains the IEEE report sources and archived legacy material.

## Structure
- `ieee/` - current IEEE conference report sources
- `legacy/` - prior PDFs and TeX sources

## Build (IEEE)
From `report/ieee/`:
- `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`

If `latexmk` is not available:
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `bibtex main`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`

Final PDFs should be placed in `output/pdf/`.
