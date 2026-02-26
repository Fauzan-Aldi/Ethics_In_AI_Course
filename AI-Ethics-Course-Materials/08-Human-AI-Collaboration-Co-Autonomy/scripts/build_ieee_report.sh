#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPORT_DIR="$ROOT/report/canonical/ieee_human_ai"
BUILD_DIR="$REPORT_DIR/build"
OUTPUT_DIR="$REPORT_DIR/output"
OUTPUT_PDF="$OUTPUT_DIR/human_ai_interaction_ieee.pdf"

if ! command -v latexmk >/dev/null 2>&1; then
  echo "ERROR: latexmk is required but not found." >&2
  exit 1
fi

mkdir -p "$BUILD_DIR" "$OUTPUT_DIR"

pushd "$REPORT_DIR" >/dev/null
latexmk \
  -pdf \
  -interaction=nonstopmode \
  -halt-on-error \
  -file-line-error \
  -output-directory="$BUILD_DIR" \
  main.tex
popd >/dev/null

cp "$BUILD_DIR/main.pdf" "$OUTPUT_PDF"
rm -f "$BUILD_DIR/main.pdf"

echo "IEEE report built: $OUTPUT_PDF"
