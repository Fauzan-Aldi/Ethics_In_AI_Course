# Report

This folder contains the IEEE formatted report source plus assets and legacy variants.

## Structure
- `src/` - LaTeX source for the IEEE report
- `assets/` - figures referenced by the report
- `build/` - compiled PDF output (gitignored)
- `legacy/` - prior report variants and bundles for traceability
- `references/` - external PDFs and reference materials

## Build (IEEE)
From `report/src/`:
```bash
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=../build main.tex
cd ../build
bibtex main
cd ../src
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=../build main.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=../build main.tex
```

The output PDF will appear in `report/build/`.
