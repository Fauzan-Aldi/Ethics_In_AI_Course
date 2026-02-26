#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPORT_PDF="$ROOT_DIR/report/AI_at_Scale_Report.pdf"
OUT_DIR="$ROOT_DIR/tmp/pdfs"

if ! command -v pdftoppm >/dev/null 2>&1; then
  echo "Error: pdftoppm is required but not installed (poppler)."
  exit 1
fi

if [[ ! -f "$REPORT_PDF" ]]; then
  echo "Error: report PDF not found at $REPORT_PDF"
  exit 1
fi

mkdir -p "$OUT_DIR"

pdftoppm -png "$REPORT_PDF" "$OUT_DIR/ai_at_scale_report"

echo "Rendered PDF pages to $OUT_DIR"
