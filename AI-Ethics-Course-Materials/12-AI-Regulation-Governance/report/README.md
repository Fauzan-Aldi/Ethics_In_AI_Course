# Report Folder

This folder contains the canonical IEEE format report for Topic 12.

## Main files
- `AI_Regulation_Governance_Report.tex` - canonical IEEE source
- `AI_Regulation_Governance_Report.pdf` - compiled report
- `references.bib` - bibliography with primary official sources

## Build
From repository root:
```bash
make report
```

Or directly:
```bash
bash scripts/build_report.sh
```

## Figure and table linkage
The report consumes pipeline outputs from:
- `../code/outputs/figures/`
- `../code/outputs/tables/`

Run `make pipeline` before `make report` if data changed.

## Archive
Legacy or non canonical assets are retained under:
- `report/archive/legacy_safety_alignment/`
- `report/archive/templates/`
- `report/archive/source_docs/`
