# Report Folder

This folder contains the canonical IEEE-format report and archived legacy reports.

## Canonical report

- `AI_at_Scale_Report.tex`
- `AI_at_Scale_Report.pdf`

## Archive

`archive/` stores legacy report variants retained for reference.

## Build

From repository root:

```bash
make report
```

Or directly:

```bash
bash scripts/build_report.sh
```

Build uses two `pdflatex` passes and asserts that `AI_at_Scale_Report.pdf` is produced.
