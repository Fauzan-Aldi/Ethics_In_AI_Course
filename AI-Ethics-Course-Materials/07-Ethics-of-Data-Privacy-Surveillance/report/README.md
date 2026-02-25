# Report Directory

This folder is organized into clean, purpose-specific subdirectories.

## Structure

- `evidence/`: canonical accountability evidence pack (markdown, JSON, CSV, logs, and model registry).
- `figures/`: charts used by the report and evidence discussions.
- `ieee/`: final IEEE-style report source and compiled PDF outputs.
- `archive/legacy_reports/`: older report drafts and historical PDFs retained for traceability.

## Canonical Output

Primary final report PDF:

- `report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf`

## Build

From repository root:

```bash
make report-ieee
```

Generate/refresh evidence integrity manifests:

```bash
make manifest
```

Or directly:

```bash
pdflatex -interaction=nonstopmode -halt-on-error -output-directory report/ieee/output report/ieee/main.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory report/ieee/output report/ieee/main.tex
```

## Evidence Quality

The evidence pack in `report/evidence/` is fully completed and includes:

- Impact assessment (AIA + FRIA)
- Data governance and model documentation
- Evaluation and fairness audits
- Robustness and monitoring records
- Incident response, compliance mapping, and RACI ownership
