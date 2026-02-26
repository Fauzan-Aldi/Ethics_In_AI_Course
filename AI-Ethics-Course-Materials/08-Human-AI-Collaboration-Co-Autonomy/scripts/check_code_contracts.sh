#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PYTHON_BIN="${PYTHON_BIN:-python3}"
export PYTHONPATH="$ROOT/code/src${PYTHONPATH:+:$PYTHONPATH}"

"$PYTHON_BIN" code/tools/check_notebook_contract.py
"$PYTHON_BIN" code/tools/check_notebook_inventory.py
"$PYTHON_BIN" code/tools/check_canonical_artifacts.py
"$PYTHON_BIN" -m unittest discover -s code/tests -p 'test_*.py'

echo "Code contract checks passed."
