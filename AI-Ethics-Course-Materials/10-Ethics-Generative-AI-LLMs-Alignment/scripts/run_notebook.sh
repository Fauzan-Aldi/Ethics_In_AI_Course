#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NOTEBOOK="$ROOT_DIR/code/AI_at_Scale_Assignment.ipynb"

if command -v jupyter >/dev/null 2>&1; then
  echo "Running notebook via jupyter nbconvert..."
  if jupyter nbconvert --to notebook --execute "$NOTEBOOK" --inplace; then
    echo "Notebook execution complete: $NOTEBOOK"
  else
    echo "Jupyter execution failed; falling back to Python executor."
    python3 "$ROOT_DIR/scripts/execute_notebook.py"
  fi
else
  echo "Jupyter not available; using Python executor."
  python3 "$ROOT_DIR/scripts/execute_notebook.py"
fi

python3 "$ROOT_DIR/scripts/generate_appendix_tables.py"

echo "Notebook execution complete (with appendix tables)."
