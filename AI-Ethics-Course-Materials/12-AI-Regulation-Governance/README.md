# 12-AI-Regulation-Governance

This topic folder is a complete, reproducible mini-project for comparative AI regulation and governance analysis.

## Scope

This project is aligned to Topic 12 (EU AI Act, U.S. approaches, China framework, OECD/UNESCO principles, enforcement, and certification). It provides:

- A deterministic code pipeline that generates report artifacts.
- A canonical IEEE-format technical report.
- Archived legacy safety/alignment materials retained for traceability.

Source cutoff date used in generated metrics: **February 25, 2026**.

## Clean Repository Structure

```text
.
|-- README.md
|-- Makefile
|-- .gitignore
|-- code/
|   |-- README.md
|   |-- requirements.txt
|   |-- pipeline_regulation_governance.py
|   |-- AI_Regulation_Governance_Assignment.ipynb
|   |-- data/
|   |   |-- regulatory_frameworks_master.csv
|   |   `-- enforcement_actions_sample.csv
|   |-- outputs/
|   |   |-- figures/
|   |   |-- tables/
|   |   `-- metrics/
|   `-- archive/
|       `-- legacy_safety_alignment/
|-- report/
|   |-- README.md
|   |-- AI_Regulation_Governance_Report.tex
|   |-- AI_Regulation_Governance_Report.pdf
|   |-- references.bib
|   `-- archive/
|       |-- legacy_safety_alignment/
|       |-- templates/
|       `-- source_docs/
|-- scripts/
|   |-- run_pipeline.sh
|   |-- build_report.sh
|   `-- check_repo.sh
`-- tmp/
    `-- pdfs/
```

## Quick Start

1. Install dependencies:

```bash
make setup
```

2. Generate all pipeline artifacts:

```bash
make pipeline
```

3. Build the IEEE report:

```bash
make report
```

4. Validate structure and outputs:

```bash
make check
```

## Reproducibility Workflow

1. Update `code/data/*.csv` if policy/enforcement data needs refresh.
2. Re-run `make pipeline`.
3. Rebuild the report with `make report`.
4. Re-run `make check`.

The pipeline writes deterministic artifact names under `code/outputs/` and updates `code/outputs/metrics/results_summary.json`.

## Archived Legacy Assets

Legacy materials were kept (not deleted) and moved to archive paths:

- Off-topic legacy code moved to: `code/archive/legacy_safety_alignment/`
- Legacy safety report package moved to: `report/archive/legacy_safety_alignment/`
- Legacy report templates moved to: `report/archive/templates/`
- Source reference PDF moved to: `report/archive/source_docs/`

These files remain available for audit/history but are not part of the canonical Topic-12 build.
