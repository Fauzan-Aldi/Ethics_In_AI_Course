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

echo "Repository structure and completeness checks passed."
