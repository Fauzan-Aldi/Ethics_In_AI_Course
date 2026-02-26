#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

bash scripts/generate_evidence_manifest.sh
make report-ieee
make validate-report
bash scripts/validate_project.sh

echo "[ok] Full build + validation complete"
