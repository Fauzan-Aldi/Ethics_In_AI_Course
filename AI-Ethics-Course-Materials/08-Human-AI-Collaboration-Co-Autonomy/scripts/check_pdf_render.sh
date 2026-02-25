#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PDF="$ROOT/report/canonical/ieee_human_ai/output/human_ai_interaction_ieee.pdf"
OUT_DIR="$ROOT/tmp/pdfs"
PREFIX="$OUT_DIR/human_ai_interaction_ieee_page"

if ! command -v pdftoppm >/dev/null 2>&1; then
  echo "ERROR: pdftoppm is required but not found." >&2
  exit 1
fi

if [ ! -f "$PDF" ]; then
  echo "ERROR: canonical IEEE PDF not found: $PDF" >&2
  exit 1
fi

mkdir -p "$OUT_DIR"
rm -f "$PREFIX"-*.png

pdftoppm -png "$PDF" "$PREFIX"

count="$(find "$OUT_DIR" -maxdepth 1 -type f -name 'human_ai_interaction_ieee_page-*.png' | wc -l | tr -d ' ')"
if [ "$count" = "0" ]; then
  echo "ERROR: PDF render produced no PNG pages." >&2
  exit 1
fi

echo "PDF render check passed: $count page image(s) in $OUT_DIR"
