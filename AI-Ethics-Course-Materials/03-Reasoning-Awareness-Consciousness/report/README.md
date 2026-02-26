# Report

This folder contains the IEEE report sources and legacy PDFs.

## Structure
- `ieee/` - current IEEE conference report sources
- `legacy/` - archived PDFs and prior versions

## Build (IEEE)
From `report/ieee/`:
- `make`

If `make` is unavailable:
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `bibtex main`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`

The compiled PDF is `report/ieee/main.pdf`.
