# Report Folder

This folder contains the canonical IEEE-format report for Topic-12 AI regulation and governance.

## Main Files

- `AI_Regulation_Governance_Report.tex`: canonical IEEE source (`IEEEtran`).
- `AI_Regulation_Governance_Report.pdf`: compiled report artifact.
- `references.bib`: bibliography with primary official sources.

## Build

From repository root:

```bash
make report
```

Or directly:

```bash
bash scripts/build_report.sh
```

## Figure and Table Linkage

The report consumes pipeline outputs from:

- `../code/outputs/figures/`
- `../code/outputs/tables/`

Always run `make pipeline` before `make report` if data changed.

## Archive

Legacy/non-canonical report assets are retained under:

- `report/archive/legacy_safety_alignment/`
- `report/archive/templates/`
- `report/archive/source_docs/`
