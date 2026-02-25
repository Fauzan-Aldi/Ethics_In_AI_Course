# IEEE Report Package

## Files

- `main.tex`: IEEEtran LaTeX source for the final report.
- `output/`: compiled PDF and build artifacts.

## Build

From repository root:

```bash
pdflatex -interaction=nonstopmode -halt-on-error -output-directory report/ieee/output report/ieee/main.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory report/ieee/output report/ieee/main.tex
```

## Output

Expected PDF path:

- `report/ieee/output/main.pdf`
