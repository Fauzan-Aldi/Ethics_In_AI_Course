#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PYTHON_BIN="${PYTHON_BIN:-python3}"
export PYTHONPATH="$ROOT/code/src${PYTHONPATH:+:$PYTHONPATH}"

"$PYTHON_BIN" code/tools/run_worked_examples.py
"$PYTHON_BIN" code/tools/generate_notebook_walkthrough.py

echo "Code artifacts built under code/artifacts/human_ai/canonical/analysis and code/docs/notebooks"
