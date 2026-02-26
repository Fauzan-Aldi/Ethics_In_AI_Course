#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

required_dirs=(
  "code"
  "code/data"
  "code/outputs"
  "code/outputs/figures"
  "code/outputs/tables"
  "report"
  "report/appendices"
  "report/archive"
  "scripts"
)

required_files=(
  "README.md"
  "Makefile"
  ".gitignore"
  "code/README.md"
  "code/AI_at_Scale_Advanced_Research_Notebook.ipynb"
  "code/generate_artifacts.py"
  "code/requirements.txt"
  "code/data/panel_country_year.csv"
  "report/README.md"
  "report/AI_at_Scale_Report.tex"
  "report/AI_at_Scale_Report.pdf"
  "report/appendices/appendix_concept_handbook.tex"
  "report/appendices/appendix_macro_labor_foundations.tex"
  "report/appendices/appendix_case_studies.tex"
  "report/appendices/appendix_sectoral_playbooks.tex"
  "report/appendices/appendix_country_pathways.tex"
  "report/appendices/appendix_policy_toolkit.tex"
  "report/appendices/appendix_kpi_dictionary.tex"
  "report/appendices/appendix_data_methods_replication.tex"
  "report/appendices/appendix_learning_workbook.tex"
  "report/appendices/appendix_teaching_companion.tex"
  "report/appendices/appendix_casebook_simulations.tex"
  "report/appendices/appendix_instrument_encyclopedia.tex"
  "report/appendices/appendix_research_frontiers.tex"
  "report/appendices/appendix_annotated_reading_notes.tex"
  "report/archive/ai_regulatory_frameworks_report.tex"
  "report/archive/ai_regulatory_frameworks_report.pdf"
  "report/archive/AI_at_Scale_Full_Report_legacy.tex"
  "report/archive/AI_at_Scale_Full_Report_legacy.pdf"
  "scripts/build_report.sh"
  "scripts/check_repo.sh"
)

required_figures=(
  "fig_A3_gdp_pc.png"
  "fig_A3_ai_adoption.png"
  "fig_B2_entry_shock_vs_exposure.png"
  "fig_C1_gini_vs_adoption.png"
  "fig_C2_theil_over_time.png"
  "fig_E3_training_emissions_scenarios.png"
  "fig_F2_gdp_scenarios.png"
  "fig_F2_dc_co2_scenarios.png"
)

required_tables=(
  "macro_summary.tex"
  "concentration_metrics.tex"
  "emissions_scenarios.tex"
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

for tbl in "${required_tables[@]}"; do
  if [[ ! -f "code/outputs/tables/$tbl" ]]; then
    echo "Missing required table: code/outputs/tables/$tbl"
    exit 1
  fi
done

if [[ -d report/repory ]]; then
  echo "Unexpected legacy folder remains: report/repory"
  exit 1
fi

if ! rg -n "^\\\\documentclass\\[[^]]*conference[^]]*\\]\\{IEEEtran\\}" report/AI_at_Scale_Report.tex >/dev/null; then
  echo "Canonical report is not in IEEE conference class format."
  exit 1
fi

if rg -nF "\\chapter{" report/AI_at_Scale_Report.tex >/dev/null; then
  echo "Canonical report still contains chapter-level commands."
  exit 1
fi

for appendix in \
  "appendices/appendix_concept_handbook" \
  "appendices/appendix_macro_labor_foundations" \
  "appendices/appendix_case_studies" \
  "appendices/appendix_sectoral_playbooks" \
  "appendices/appendix_country_pathways" \
  "appendices/appendix_policy_toolkit" \
  "appendices/appendix_kpi_dictionary" \
  "appendices/appendix_data_methods_replication" \
  "appendices/appendix_learning_workbook" \
  "appendices/appendix_teaching_companion" \
  "appendices/appendix_casebook_simulations" \
  "appendices/appendix_instrument_encyclopedia" \
  "appendices/appendix_research_frontiers" \
  "appendices/appendix_annotated_reading_notes"; do
  if ! rg -nF "\\input{$appendix}" report/AI_at_Scale_Report.tex >/dev/null; then
    echo "Missing appendix include in canonical report: $appendix"
    exit 1
  fi
done

if command -v pdfinfo >/dev/null 2>&1; then
  page_count="$(pdfinfo report/AI_at_Scale_Report.pdf | awk '/^Pages:/ {print $2}')"
  if [[ -z "${page_count:-}" ]]; then
    echo "Could not determine page count for report/AI_at_Scale_Report.pdf"
    exit 1
  fi
  if (( page_count < 50 )); then
    echo "Canonical report must be at least 50 pages. Current: $page_count"
    exit 1
  fi
fi

echo "Repository structure and completeness checks passed."
