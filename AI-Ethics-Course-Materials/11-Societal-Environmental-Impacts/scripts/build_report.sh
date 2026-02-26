#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPORT_DIR="$ROOT_DIR/report"
REPORT_TEX="AI_at_Scale_Report.tex"
REPORT_PDF="AI_at_Scale_Report.pdf"

if ! command -v pdflatex >/dev/null 2>&1; then
  echo "Error: pdflatex is required but not installed."
  exit 1
fi

cd "$REPORT_DIR"
pdflatex -interaction=nonstopmode -halt-on-error "$REPORT_TEX"
pdflatex -interaction=nonstopmode -halt-on-error "$REPORT_TEX"

if [[ ! -f "$REPORT_PDF" ]]; then
  echo "Error: expected output '$REPORT_PDF' was not generated."
  exit 1
fi

if command -v pdfinfo >/dev/null 2>&1; then
  page_count="$(pdfinfo "$REPORT_PDF" | awk '/^Pages:/ {print $2}')"
  if [[ -z "${page_count:-}" ]]; then
    echo "Error: could not determine page count for '$REPORT_PDF'."
    exit 1
  fi
  if (( page_count < 50 )); then
    echo "Error: '$REPORT_PDF' is $page_count pages; minimum required is 50 pages."
    exit 1
  fi
fi

echo "Report build complete: $REPORT_DIR/$REPORT_PDF"
