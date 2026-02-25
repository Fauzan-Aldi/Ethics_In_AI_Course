#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

python3 code/pipeline_regulation_governance.py \
  --framework-data code/data/regulatory_frameworks_master.csv \
  --enforcement-data code/data/enforcement_actions_sample.csv \
  --fig-out code/outputs/figures \
  --table-out code/outputs/tables \
  --metrics-out code/outputs/metrics/results_summary.json \
  --seed 42
