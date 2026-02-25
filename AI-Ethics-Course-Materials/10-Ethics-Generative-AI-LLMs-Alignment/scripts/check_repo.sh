#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

required_dirs=(
  "code"
  "code/data"
  "code/outputs"
  "code/outputs/figures"
  "report"
  "report/archive"
  "scripts"
)

required_files=(
  "README.md"
  "Makefile"
  ".gitignore"
  "code/README.md"
  "code/AI_at_Scale_Assignment.ipynb"
  "code/requirements.txt"
  "code/data/panel_country_year.csv"
  "report/README.md"
  "report/AI_at_Scale_Report.tex"
  "report/AI_at_Scale_Report.pdf"
  "report/archive/generative_ai_alignment_methods_harms_governance.pdf"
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

if ! rg -nF "\\documentclass[conference]{IEEEtran}" report/AI_at_Scale_Report.tex >/dev/null; then
  echo "Report is not in IEEE conference format."
  exit 1
fi

if ! rg -nF "\\graphicspath{{../code/outputs/figures/}}" report/AI_at_Scale_Report.tex >/dev/null; then
  echo "Report figure path is not configured to code/outputs/figures."
  exit 1
fi

echo "Repository structure check passed."
