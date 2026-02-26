# Report

This folder contains the IEEE report sources plus legacy narrative PDFs used in earlier drafts.

## Structure
- `ieee/` - canonical IEEE report source (`main.tex`, `references.bib`, `sections/`, `figures/`)
- `legacy/` - prior narrative PDFs retained for reference

## Canonical output
- `report/ieee/main.pdf`

## Build (IEEE)
From `report/ieee/`:
```bash
make
```

If `make` is unavailable:
```bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

## Legacy PDFs
See `report/legacy/README.md` for a description of the earlier narrative PDFs.
