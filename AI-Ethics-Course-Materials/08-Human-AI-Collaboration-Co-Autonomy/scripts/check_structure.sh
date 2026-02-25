#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

required_files=(
  "README.md"
  "code/README.md"
  "report/README.md"
  "code/notebooks/human_ai/human_ai_interaction_paperready_v4.ipynb"
  "report/canonical/ieee_human_ai/main.tex"
  "code/archive/manifest.csv"
  "report/archive/manifest.csv"
)

for file in "${required_files[@]}"; do
  if [ ! -f "$file" ]; then
    echo "ERROR: required file missing: $file" >&2
    exit 1
  fi
done

if find . -name '.DS_Store' -type f | grep -q .; then
  echo "ERROR: .DS_Store files found." >&2
  find . -name '.DS_Store' -type f >&2
  exit 1
fi

active_roots=(
  code/notebooks
  code/artifacts
  code/requirements
  report/active
  report/canonical
)

bad_names="$(find "${active_roots[@]}" -type f | grep -E '[[:space:]()]|–|—|‑' || true)"
if [ -n "$bad_names" ]; then
  echo "ERROR: active filenames must not contain spaces, parentheses, or Unicode dashes:" >&2
  echo "$bad_names" >&2
  exit 1
fi

echo "Structure checks passed."
