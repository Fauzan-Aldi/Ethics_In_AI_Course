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
  "report/sections"
  "scripts"
)

required_files=(
  "README.md"
  "Makefile"
  ".gitignore"
  "LICENSE"
  "CITATION.cff"
  "CONTRIBUTING.md"
  "code/README.md"
  "code/AI_at_Scale_Assignment.ipynb"
  "code/requirements.txt"
  "code/data/panel_country_year.csv"
  "report/README.md"
  "report/AI_at_Scale_Report.tex"
  "report/AI_at_Scale_Report.pdf"
  "report/sections/00_frontmatter.tex"
  "report/sections/01_exec_summary.tex"
  "report/sections/02_intro_scope.tex"
  "report/sections/03_literature_review.tex"
  "report/sections/04_data_methods.tex"
  "report/sections/05_macro_impacts.tex"
  "report/sections/06_labor_impacts.tex"
  "report/sections/07_inequality_distribution.tex"
  "report/sections/08_alignment_safety.tex"
  "report/sections/09_compute_geopolitics.tex"
  "report/sections/10_environmental_impacts.tex"
  "report/sections/11_governance_policy.tex"
  "report/sections/12_case_studies.tex"
  "report/sections/13_integrated_scenarios.tex"
  "report/sections/14_discussion_limitations.tex"
  "report/sections/15_conclusion.tex"
  "report/sections/90_appendix_data_dictionary.tex"
  "report/sections/91_appendix_parameters.tex"
  "report/sections/92_appendix_additional_figures.tex"
  "report/sections/93_appendix_glossary.tex"
  "report/sections/94_appendix_simulation_runs.tex"
  "report/sections/95_appendix_policy_catalog.tex"
  "report/sections/96_appendix_alignment_eval_catalog.tex"
  "report/sections/97_appendix_literature_matrix.tex"
  "report/sections/98_appendix_extended_tables.tex"
  "report/sections/99_references.tex"
  "report/archive/generative_ai_alignment_methods_harms_governance.pdf"
  "scripts/build_report.sh"
  "scripts/run_notebook.sh"
  "scripts/generate_appendix_tables.py"
  "scripts/render_pdf.sh"
  "scripts/check_repo.sh"
)

required_figures=(
  "fig_A3_gdp_pc.png"
  "fig_A3_ai_adoption.png"
  "fig_A3_datacenter_twh.png"
  "fig_A3_datacenter_tco2.png"
  "fig_A4_productivity_decomposition.png"
  "fig_B2_entry_shock_vs_exposure.png"
  "fig_B3_sector_exposure_heatmap.png"
  "fig_B4_entry_decline_by_sector.png"
  "fig_C1_gini_vs_adoption.png"
  "fig_C2_theil_over_time.png"
  "fig_C3_capital_labor_share.png"
  "fig_C4_within_between_inequality.png"
  "fig_D2_cloud_shares.png"
  "fig_D2_gpu_shares.png"
  "fig_D2_foundry_shares.png"
  "fig_D3_compute_cost_curve.png"
  "fig_D4_supply_chain_chokepoints.png"
  "fig_E3_training_emissions_scenarios.png"
  "fig_E4_inference_emissions_scenarios.png"
  "fig_E5_water_use_scenarios.png"
  "fig_F2_gdp_scenarios.png"
  "fig_F2_dc_co2_scenarios.png"
  "fig_F3_policy_sensitivity.png"
  "fig_F4_distributional_outcomes.png"
  "fig_G1_alignment_risk_taxonomy.png"
  "fig_G2_eval_coverage_matrix.png"
  "fig_H1_policy_stack.png"
  "fig_I1_case_study_outcomes.png"
  "fig_J1_readiness_index.png"
  "fig_J2_policy_capacity_radar.png"
  "fig_K1_value_flow_bars.png"
  "fig_K2_capture_scatter.png"
  "fig_L1_monte_carlo_gdp.png"
  "fig_L2_sensitivity_tornado.png"
  "fig_M1_risk_register_heatmap.png"
)

required_tables=(
  "tab_A1_panel_summary.tex"
  "tab_B1_occupation_summary.tex"
  "tab_C1_inequality_decomposition.tex"
  "tab_D1_hhi_summary.tex"
  "tab_E1_emissions_params.tex"
  "tab_G1_alignment_methods.tex"
  "tab_H1_policy_matrix.tex"
  "tab_I1_case_study_metrics.tex"
  "tab_J1_readiness_index.tex"
  "tab_K1_value_flow.tex"
  "tab_L1_monte_carlo_summary.tex"
  "tab_L2_sensitivity_inputs.tex"
  "tab_M1_risk_register.tex"
  "tab_simulation_runs.tex"
  "tab_policy_catalog.tex"
  "tab_alignment_eval_catalog.tex"
  "tab_literature_matrix.tex"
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

for tab in "${required_tables[@]}"; do
  if [[ ! -f "code/outputs/tables/$tab" ]]; then
    echo "Missing required table: code/outputs/tables/$tab"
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

# Page count check (prefer pdfinfo)
if command -v pdfinfo >/dev/null 2>&1; then
  pages="$(pdfinfo report/AI_at_Scale_Report.pdf | awk -F: '/Pages/ {gsub(/ /, "", $2); print $2}')"
  if [[ -z "$pages" ]]; then
    echo "Could not read page count with pdfinfo."
    exit 1
  fi
  if (( pages < 50 )); then
    echo "Report page count ${pages} is below 50."
    exit 1
  fi
  echo "Report page count: ${pages}"
else
  python3 - <<'PY'
from pathlib import Path
try:
    from pypdf import PdfReader
except Exception as exc:
    raise SystemExit("pypdf is required for page count check when pdfinfo is unavailable.") from exc

pdf_path = Path("report/AI_at_Scale_Report.pdf")
if not pdf_path.exists():
    raise SystemExit("Missing report/AI_at_Scale_Report.pdf")

reader = PdfReader(str(pdf_path))
pages = len(reader.pages)
if pages < 50:
    raise SystemExit(f"Report page count {pages} is below 50.")
print(f"Report page count: {pages}")
PY
fi

echo "Repository structure check passed."
