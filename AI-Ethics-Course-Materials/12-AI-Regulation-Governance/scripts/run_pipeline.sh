#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

export MPLCONFIGDIR="${MPLCONFIGDIR:-$ROOT_DIR/tmp/mplconfig}"
mkdir -p "$MPLCONFIGDIR"
export MPLBACKEND="${MPLBACKEND:-Agg}"

pick_python() {
  local candidates=()
  if [[ -n "${PYTHON_BIN:-}" ]]; then
    candidates+=("${PYTHON_BIN}")
  fi
  candidates+=("python3" "/Library/Frameworks/Python.framework/Versions/3.10/bin/python3")

  for py in "${candidates[@]}"; do
    if ! command -v "$py" >/dev/null 2>&1 && [[ ! -x "$py" ]]; then
      continue
    fi
    if "$py" - <<'PY' >/dev/null 2>&1
import numpy  # noqa: F401
import pandas  # noqa: F401
import matplotlib  # noqa: F401
PY
    then
      echo "$py"
      return 0
    fi
  done

  echo "Error: no Python interpreter with numpy/pandas/matplotlib found." >&2
  return 1
}

PYTHON_EXEC="$(pick_python)"

"$PYTHON_EXEC" code/pipeline_regulation_governance.py \
  --framework-data code/data/regulatory_frameworks_master.csv \
  --enforcement-data code/data/enforcement_actions_sample.csv \
  --fig-out code/outputs/figures \
  --table-out code/outputs/tables \
  --metrics-out code/outputs/metrics/results_summary.json \
  --domain-data code/data/domain_governance_profiles.csv \
  --case-data code/data/case_studies_extended.csv \
  --extended-fig-out code/outputs/figures/extended \
  --extended-table-out code/outputs/tables/extended \
  --extended-metrics-out code/outputs/metrics/extended_results_summary.json \
  --seed 42
