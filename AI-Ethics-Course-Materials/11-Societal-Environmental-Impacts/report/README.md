# Report Folder

This folder contains the canonical IEEE-format report and archived legacy reports.

## Canonical report

- `AI_at_Scale_Report.tex`
- `AI_at_Scale_Report.pdf`

## Learning appendices

- `appendices/appendix_concept_handbook.tex`
- `appendices/appendix_macro_labor_foundations.tex`
- `appendices/appendix_case_studies.tex`
- `appendices/appendix_sectoral_playbooks.tex`
- `appendices/appendix_country_pathways.tex`
- `appendices/appendix_policy_toolkit.tex`
- `appendices/appendix_kpi_dictionary.tex`
- `appendices/appendix_data_methods_replication.tex`
- `appendices/appendix_learning_workbook.tex`
- `appendices/appendix_teaching_companion.tex`
- `appendices/appendix_casebook_simulations.tex`
- `appendices/appendix_instrument_encyclopedia.tex`
- `appendices/appendix_research_frontiers.tex`
- `appendices/appendix_annotated_reading_notes.tex`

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

Build uses two `pdflatex` passes, asserts that `AI_at_Scale_Report.pdf` is produced, and enforces a minimum 50-page output.
