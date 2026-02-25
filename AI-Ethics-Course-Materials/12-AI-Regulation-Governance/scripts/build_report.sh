#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPORT_DIR="$ROOT_DIR/report"
REPORT_TEX="AI_Regulation_Governance_Report.tex"
REPORT_PDF="AI_Regulation_Governance_Report.pdf"

if ! command -v pdflatex >/dev/null 2>&1; then
  echo "Error: pdflatex is required but not installed."
  exit 1
fi

cd "$REPORT_DIR"

pdflatex -interaction=nonstopmode -halt-on-error "$REPORT_TEX"
if command -v bibtex >/dev/null 2>&1; then
  bibtex "${REPORT_TEX%.tex}" || true
fi
pdflatex -interaction=nonstopmode -halt-on-error "$REPORT_TEX"
pdflatex -interaction=nonstopmode -halt-on-error "$REPORT_TEX"

if [[ ! -f "$REPORT_PDF" ]]; then
  echo "Error: expected output '$REPORT_PDF' was not generated."
  exit 1
fi

echo "Report build complete: $REPORT_DIR/$REPORT_PDF"
