# Report Directory

This folder contains the final IEEE report plus the canonical evidence pack used to justify accountability claims.

## Structure
- `evidence/` - canonical accountability evidence pack (markdown, JSON, CSV, logs, model registry)
- `figures/` - charts referenced by the report
- `ieee/` - IEEE report source and compiled PDF outputs
- `archive/legacy_reports/` - older report drafts preserved for traceability

## Canonical output
- `report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf`

## Build
```bash
make report-ieee
```

Or manually:
```bash
pdflatex -interaction=nonstopmode -halt-on-error -output-directory report/ieee/output report/ieee/main.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory report/ieee/output report/ieee/main.tex
```

## Evidence integrity
Generate and verify the evidence manifest:
```bash
make manifest
```

The manifest lives at:
- `report/evidence/manifest.json`
- `report/evidence/manifest.sha256`

## Evidence content
The evidence pack contains:
- Impact assessment (AIA + FRIA)
- Datasheet and model card
- Evaluation and fairness audits
- Robustness and monitoring reports
- Incident response, compliance mapping, and RACI ownership

See `report/evidence/README.md` for a file by file explanation.
