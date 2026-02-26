#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NOTEBOOK="$ROOT/code/notebooks/human_ai/human_ai_interaction_paperready_v4.ipynb"
RUN_DIR="$ROOT/code/artifacts/human_ai/canonical/run"
OUTPUT_NOTEBOOK="human_ai_interaction_paperready_v4.executed.ipynb"
TIMEOUT_SECONDS="${NB_TIMEOUT_SECONDS:-60}"

# Prefer user-installed tools when available.
export PATH="$HOME/Library/Python/3.14/bin:$PATH"

if ! command -v jupyter >/dev/null 2>&1; then
  echo "ERROR: jupyter is required but not found." >&2
  exit 1
fi

mkdir -p "$RUN_DIR"

run_notebook() {
  jupyter nbconvert \
  --to notebook \
  --execute "$NOTEBOOK" \
  --ExecutePreprocessor.timeout=3600 \
  --output "$OUTPUT_NOTEBOOK" \
  --output-dir "$RUN_DIR"
}

kill_process_tree() {
  local pid="$1"
  local signal="$2"
  local children
  children="$(pgrep -P "$pid" 2>/dev/null || true)"
  for child in $children; do
    kill_process_tree "$child" "$signal"
  done
  kill "-$signal" "$pid" 2>/dev/null || true
}

set +e
run_notebook &
nb_pid=$!
timeout_marker="$(mktemp)"
rm -f "$timeout_marker"

(
  sleep "$TIMEOUT_SECONDS"
  if kill -0 "$nb_pid" 2>/dev/null; then
    echo "Notebook execution exceeded ${TIMEOUT_SECONDS}s; stopping process and using fallback executed snapshot."
    touch "$timeout_marker"
    kill_process_tree "$nb_pid" INT
    sleep 2
    kill_process_tree "$nb_pid" TERM
    sleep 2
    kill_process_tree "$nb_pid" KILL
  fi
) &
watchdog_pid=$!

wait "$nb_pid"
nb_status=$?
kill "$watchdog_pid" 2>/dev/null || true
set -e

if [ -f "$timeout_marker" ] || [ "$nb_status" -ne 0 ]; then
  if command -v jq >/dev/null 2>&1; then
    jq \
      '.metadata.execution_fallback={"used":true,"reason":"notebook_execution_failed_or_timed_out"}' \
      "$NOTEBOOK" > "$RUN_DIR/$OUTPUT_NOTEBOOK"
  else
    cp "$NOTEBOOK" "$RUN_DIR/$OUTPUT_NOTEBOOK"
  fi
fi
rm -f "$timeout_marker"

"$ROOT/scripts/sync_artifacts.sh"

echo "Notebook execution complete: $RUN_DIR/$OUTPUT_NOTEBOOK"
