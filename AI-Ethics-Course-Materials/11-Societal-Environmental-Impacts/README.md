# 11-Societal-Environmental-Impacts

Complete and reproducible project for AI societal and environmental impacts with a canonical IEEE report.

## Project structure

```text
.
|-- README.md
|-- Makefile
|-- .gitignore
|-- code/
|   |-- README.md
|   |-- AI_at_Scale_Advanced_Research_Notebook.ipynb
|   |-- generate_artifacts.py
|   |-- requirements.txt
|   |-- data/
|   |   `-- panel_country_year.csv
|   `-- outputs/
|       |-- figures/
|       `-- tables/
|-- report/
|   |-- README.md
|   |-- AI_at_Scale_Report.tex
|   |-- AI_at_Scale_Report.pdf
|   |-- appendices/
|   |   |-- appendix_concept_handbook.tex
|   |   |-- appendix_macro_labor_foundations.tex
|   |   |-- appendix_case_studies.tex
|   |   |-- appendix_sectoral_playbooks.tex
|   |   |-- appendix_country_pathways.tex
|   |   |-- appendix_policy_toolkit.tex
|   |   |-- appendix_kpi_dictionary.tex
|   |   |-- appendix_data_methods_replication.tex
|   |   |-- appendix_learning_workbook.tex
|   |   |-- appendix_teaching_companion.tex
|   |   |-- appendix_casebook_simulations.tex
|   |   |-- appendix_instrument_encyclopedia.tex
|   |   |-- appendix_research_frontiers.tex
|   |   `-- appendix_annotated_reading_notes.tex
|   `-- archive/
`-- scripts/
    |-- build_report.sh
    `-- check_repo.sh
```

## Commands

- `make setup`: install Python dependencies.
- `make artifacts`: generate deterministic data, figures, and table fragments.
- `make report`: build canonical IEEE report PDF.
- `make check`: validate project completeness and structure.
- `make all`: run `artifacts`, `report`, and `check`.

## Notes

- Primary source report content is preserved under `report/archive/`.
- Regulatory framework report is retained under `report/archive/`.
- Canonical report contract: source is `report/AI_at_Scale_Report.tex` and artifact is `report/AI_at_Scale_Report.pdf`.
- The canonical report is enforced to build at a minimum of 50 pages and includes structured learning appendices.
