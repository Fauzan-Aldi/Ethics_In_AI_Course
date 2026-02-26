# Report Folder

This folder contains the canonical IEEE format report plus learning appendices and archives.

## Canonical report
- `AI_at_Scale_Report.tex`
- `AI_at_Scale_Report.pdf`

## Learning appendices
- `appendices/appendix_concept_handbook.tex`
- `appendices/appendix_case_studies.tex`
- `appendices/appendix_policy_toolkit.tex`
- `appendices/appendix_kpi_dictionary.tex`
- `appendices/appendix_learning_workbook.tex`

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

Build uses two `pdflatex` passes, asserts that `AI_at_Scale_Report.pdf` is produced, and enforces a minimum 20 page output.
