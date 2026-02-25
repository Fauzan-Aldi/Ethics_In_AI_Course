# Code Folder

This folder contains the reproducible pipeline and notebook for Topic-12 AI regulation and governance analysis.

## Main Files

- `pipeline_regulation_governance.py`: canonical artifact generator.
- `AI_Regulation_Governance_Assignment.ipynb`: executable notebook view of the same workflow.
- `data/regulatory_frameworks_master.csv`: framework-level policy dataset.
- `data/enforcement_actions_sample.csv`: sample enforcement actions dataset.
- `outputs/figures/`: report-linked figures.
- `outputs/tables/`: report-linked CSV and LaTeX tables.
- `outputs/metrics/results_summary.json`: machine-readable run summary.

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

## Output Contracts

The pipeline always writes:

- Figures:
  - `fig_regime_bindingness.png`
  - `fig_obligation_coverage_heatmap.png`
  - `fig_penalty_ceiling_comparison.png`
  - `fig_enforcement_actions_by_year.png`
  - `fig_enforcement_actions_by_sector.png`
  - `fig_certification_pathway_map.png`
  - `fig_compliance_timeline.png`
  - `fig_policy_gap_matrix.png`
- Tables:
  - `tab_framework_comparison.csv/.tex`
  - `tab_enforcement_summary.csv/.tex`
  - `tab_certification_mapping.csv/.tex`
  - `tab_timeline.csv/.tex`
  - `tab_recommendations.csv/.tex`
- Metrics JSON:
  - `results_summary.json`
