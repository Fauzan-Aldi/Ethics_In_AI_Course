# IEEE Report Package

## Files

- `main.tex`: IEEEtran LaTeX source for the final report.
- `output/`: compiled PDF and build artifacts.

## Build

From repository root:

```bash
make report-ieee
```

Or manually:

```bash
pdflatex -interaction=nonstopmode -halt-on-error -output-directory report/ieee/output report/ieee/main.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory report/ieee/output report/ieee/main.tex
```

## Output

- `report/ieee/output/main.pdf`
- `report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf`

## Completeness Validation

Run the report-only completeness gate:

```bash
make validate-report
```

This validates:

- PDF page count is at least 50.
- Required report section themes are present.
- Bibliography is included.
