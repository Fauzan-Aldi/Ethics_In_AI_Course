# Code Folder

This folder contains the reproducible pipeline and notebook for Topic 12 governance analysis.

## Main files
- `pipeline_regulation_governance.py` - canonical artifact generator
- `AI_Regulation_Governance_Assignment.ipynb` - notebook view of the same workflow
- `data/regulatory_frameworks_master.csv` - policy framework dataset
- `data/enforcement_actions_sample.csv` - enforcement actions dataset
- `outputs/figures/` - report linked figures
- `outputs/tables/` - report linked CSV and LaTeX tables
- `outputs/metrics/results_summary.json` - machine readable run summary

## Run
From repository root:
```bash
python3 code/pipeline_regulation_governance.py \
  --framework-data code/data/regulatory_frameworks_master.csv \
  --enforcement-data code/data/enforcement_actions_sample.csv \
  --fig-out code/outputs/figures \
  --table-out code/outputs/tables \
  --metrics-out code/outputs/metrics/results_summary.json \
  --seed 42
```

Or simply:
```bash
make pipeline
```

## Output contracts
The pipeline always writes:
- Figures: regime bindingness, obligation coverage heatmap, penalty ceiling comparison, enforcement by sector and year, certification pathway map, compliance timeline, policy gap matrix
- Tables: framework comparison, enforcement summary, certification mapping, timeline, recommendations (CSV and LaTeX)
- Metrics JSON: `results_summary.json`
