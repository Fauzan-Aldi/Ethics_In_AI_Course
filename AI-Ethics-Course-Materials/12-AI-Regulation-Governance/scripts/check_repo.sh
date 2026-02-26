#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

required_dirs=(
  "code"
  "code/data"
  "code/outputs"
  "code/outputs/figures"
  "code/outputs/figures/extended"
  "code/outputs/tables"
  "code/outputs/tables/extended"
  "code/outputs/metrics"
  "code/archive"
  "code/archive/legacy_safety_alignment"
  "report"
  "report/archive"
  "report/archive/legacy_safety_alignment"
  "report/archive/templates"
  "report/archive/source_docs"
  "scripts"
  "tmp/pdfs"
)

required_files=(
  "README.md"
  "Makefile"
  ".gitignore"
  "code/README.md"
  "code/requirements.txt"
  "code/pipeline_regulation_governance.py"
  "code/AI_Regulation_Governance_Assignment.ipynb"
  "code/data/regulatory_frameworks_master.csv"
  "code/data/enforcement_actions_sample.csv"
  "code/data/domain_governance_profiles.csv"
  "code/data/case_studies_extended.csv"
  "code/outputs/metrics/results_summary.json"
  "code/outputs/metrics/extended_results_summary.json"
  "report/README.md"
  "report/AI_Regulation_Governance_Report.tex"
  "report/AI_Regulation_Governance_Report.pdf"
  "report/references.bib"
  "report/archive/legacy_safety_alignment/adversarial_report_package/report.tex"
  "report/archive/templates/report_template_autonomous_safety.tex"
  "report/archive/source_docs/comparative_analysis_ai_regulatory_frameworks_enforcement.pdf"
  "scripts/run_pipeline.sh"
  "scripts/build_report.sh"
  "scripts/check_repo.sh"
)

required_figures=(
  "fig_regime_bindingness.png"
  "fig_obligation_coverage_heatmap.png"
  "fig_penalty_ceiling_comparison.png"
  "fig_enforcement_actions_by_year.png"
  "fig_enforcement_actions_by_sector.png"
  "fig_certification_pathway_map.png"
  "fig_compliance_timeline.png"
  "fig_policy_gap_matrix.png"
)

required_tables=(
  "tab_framework_comparison"
  "tab_enforcement_summary"
  "tab_certification_mapping"
  "tab_timeline"
  "tab_recommendations"
)

required_extended_figures=(
  "fig_domain_risk_scorecard.png"
  "fig_domain_control_coverage_heatmap.png"
  "fig_case_study_gap_heatmap.png"
  "fig_neyman_pearson_thresholds.png"
  "fig_calibration_reliability.png"
  "fig_pac_bayes_bound_curve.png"
  "fig_domain_case_network.png"
  "fig_domain_residual_risk_waterfall.png"
)

required_extended_tables=(
  "tab_domain_module_overview"
  "tab_case_study_matrix"
  "tab_math_proof_walkthrough"
  "tab_domain_control_checklist"
  "tab_threshold_policy_recommendations"
)

for dir in "${required_dirs[@]}"; do
  if [[ ! -d "$dir" ]]; then
    echo "Missing required directory: $dir"
    exit 1
  fi
done

for file in "${required_files[@]}"; do
  if [[ ! -f "$file" ]]; then
    echo "Missing required file: $file"
    exit 1
  fi
done

for fig in "${required_figures[@]}"; do
  if [[ ! -f "code/outputs/figures/$fig" ]]; then
    echo "Missing required figure: code/outputs/figures/$fig"
    exit 1
  fi
done

for fig in "${required_extended_figures[@]}"; do
  if [[ ! -f "code/outputs/figures/extended/$fig" ]]; then
    echo "Missing required extended figure: code/outputs/figures/extended/$fig"
    exit 1
  fi
done

for tbl in "${required_tables[@]}"; do
  if [[ ! -f "code/outputs/tables/${tbl}.csv" ]]; then
    echo "Missing required table CSV: code/outputs/tables/${tbl}.csv"
    exit 1
  fi
  if [[ ! -f "code/outputs/tables/${tbl}.tex" ]]; then
    echo "Missing required table LaTeX: code/outputs/tables/${tbl}.tex"
    exit 1
  fi
done

for tbl in "${required_extended_tables[@]}"; do
  if [[ ! -f "code/outputs/tables/extended/${tbl}.csv" ]]; then
    echo "Missing required extended table CSV: code/outputs/tables/extended/${tbl}.csv"
    exit 1
  fi
  if [[ ! -f "code/outputs/tables/extended/${tbl}.tex" ]]; then
    echo "Missing required extended table LaTeX: code/outputs/tables/extended/${tbl}.tex"
    exit 1
  fi
done

if ! rg -nF "\\documentclass[conference]{IEEEtran}" report/AI_Regulation_Governance_Report.tex >/dev/null; then
  echo "Report is not in IEEE conference format."
  exit 1
fi

if ! rg -nF "\\graphicspath{{../code/outputs/figures/}}" report/AI_Regulation_Governance_Report.tex >/dev/null; then
  echo "Report figure path is not configured to code/outputs/figures."
  exit 1
fi

if [[ -f report/report.tex ]]; then
  echo "Legacy non-canonical report/report.tex should have been archived."
  exit 1
fi

if [[ -f code/alignment_shift_aware_paper_ready.py ]]; then
  echo "Legacy non-canonical code/alignment_shift_aware_paper_ready.py should have been archived."
  exit 1
fi

echo "Repository structure and artifact checks passed."
