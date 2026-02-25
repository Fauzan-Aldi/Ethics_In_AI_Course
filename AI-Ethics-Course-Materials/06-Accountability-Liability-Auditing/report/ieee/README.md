# IEEE Report (Conference Format)

This folder contains the IEEE-style conference paper derived from the long report.

## Build
From the repo root:

```bash
cd report/ieee
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

Copy the final PDF to:
- `output/pdf/AI_Accountability_IEEE.pdf`

## Visual Review
Render pages into `tmp/pdfs/`:

```bash
pdftoppm -png output/pdf/AI_Accountability_IEEE.pdf tmp/pdfs/AI_Accountability_IEEE
```

## Notes
- If `IEEEtran` is missing, install a full TeX distribution (for example, MacTeX or TeX Live).
