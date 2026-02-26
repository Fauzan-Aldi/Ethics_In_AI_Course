# IEEE Report (Conference Format)

This folder contains the IEEE style paper derived from the long form report.

## Build
From the topic root:
```bash
cd report/ieee
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

Copy the final PDF to:
- `output/pdf/AI_Accountability_IEEE.pdf`

## Visual review
Render pages into `tmp/pdfs/`:
```bash
pdftoppm -png output/pdf/AI_Accountability_IEEE.pdf tmp/pdfs/AI_Accountability_IEEE
```

## Notes
If `IEEEtran` is missing, install a full TeX distribution (MacTeX or TeX Live).
