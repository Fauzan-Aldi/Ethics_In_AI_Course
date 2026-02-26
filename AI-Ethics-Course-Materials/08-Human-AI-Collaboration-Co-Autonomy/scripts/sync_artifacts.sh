#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$ROOT/code/artifacts/human_ai/canonical"

required=(
  main_results.csv
  main_results.tex
  gaming_results.csv
  gaming_results.tex
  harm_vs_ctr.png
  harm_vs_wellbeingauc.png
  gamed_harm_vs_ctr.png
  gamed_harm_vs_wellbeingauc.png
)

sources=(
  "$ROOT/code/notebooks/human_ai/paper_artifacts"
  "$ROOT/code/notebooks/human_ai/artifacts_hai_advanced"
  "$ROOT/code/artifacts/human_ai/canonical"
)

mkdir -p "$DEST"

missing=0
for artifact in "${required[@]}"; do
  copied=0
  for src in "${sources[@]}"; do
    if [ -f "$src/$artifact" ]; then
      if [ "$src/$artifact" != "$DEST/$artifact" ]; then
        cp "$src/$artifact" "$DEST/$artifact"
      fi
      copied=1
      break
    fi
  done
  if [ "$copied" -eq 0 ]; then
    echo "ERROR: required artifact not found: $artifact" >&2
    missing=1
  fi
done

if [ "$missing" -ne 0 ]; then
  exit 1
fi

echo "Canonical artifacts synced to $DEST"
