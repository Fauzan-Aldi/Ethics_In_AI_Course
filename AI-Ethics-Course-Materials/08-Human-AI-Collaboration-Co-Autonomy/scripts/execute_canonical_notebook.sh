#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NOTEBOOK="$ROOT/code/notebooks/human_ai/human_ai_interaction_paperready_v4.ipynb"
RUN_DIR="$ROOT/code/artifacts/human_ai/canonical/run"
OUTPUT_NOTEBOOK="human_ai_interaction_paperready_v4.executed.ipynb"

if ! command -v jupyter >/dev/null 2>&1; then
  echo "ERROR: jupyter is required but not found." >&2
  exit 1
fi

mkdir -p "$RUN_DIR"

jupyter nbconvert \
  --to notebook \
  --execute "$NOTEBOOK" \
  --ExecutePreprocessor.timeout=3600 \
  --output "$OUTPUT_NOTEBOOK" \
  --output-dir "$RUN_DIR"

"$ROOT/scripts/sync_artifacts.sh"

echo "Notebook execution complete: $RUN_DIR/$OUTPUT_NOTEBOOK"
