#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

fail() {
  echo "[fail] $1" >&2
  exit 1
}

echo "[check] Required directories"
for d in answers answers/artifacts code report report/evidence report/figures report/ieee report/ieee/output docs scripts; do
  [ -d "$d" ] || fail "Missing directory: $d"
done

echo "[check] Required report outputs"
for f in report/ieee/main.tex report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf report/evidence/README.md; do
  [ -f "$f" ] || fail "Missing file: $f"
done

echo "[check] Report completeness gates"
python3 scripts/validate_report_completeness.py || fail "Report completeness validation failed"

echo "[check] JSON validity"
while IFS= read -r jf; do
  jq empty "$jf" || fail "Invalid JSON: $jf"
done < <(find report/evidence answers/artifacts -maxdepth 1 -type f -name "*.json" | sort)

echo "[check] Placeholder scan (non-notebook docs/artifacts)"
if rg -n "TODO|TBD|FIXME" \
  README.md report/README.md report/evidence report/ieee/README.md code/README.md answers/README.md answers/artifacts docs \
  --glob '!*.ipynb' --glob '!*.pdf' --glob '!*.png' --glob '!*.joblib' ; then
  fail "Unresolved placeholders detected"
fi

echo "[check] Completed notebook copies"
for f in code/Accountability_Frameworks_AI_Assignment_COMPLETED.ipynb answers/Accountability_Frameworks_AI_Assignment_COMPLETED.ipynb; do
  [ -f "$f" ] || fail "Missing completed notebook copy: $f"
  if rg -n "TODO|TBD" "$f" > /dev/null; then
    fail "Completed notebook still contains placeholders: $f"
  fi
done

echo "[check] Manifest integrity"
[ -f report/evidence/manifest.json ] || fail "Missing manifest.json"
[ -f report/evidence/manifest.sha256 ] || fail "Missing manifest.sha256"

if ! shasum -a 256 -c report/evidence/manifest.sha256 > /tmp/manifest_check.log 2>&1; then
  cat /tmp/manifest_check.log
  fail "Manifest checksum verification failed"
fi

echo "[check] Evidence semantic validation"
python3 scripts/validate_evidence_content.py || fail "Evidence semantic validation failed"

echo "[ok] Validation passed"
