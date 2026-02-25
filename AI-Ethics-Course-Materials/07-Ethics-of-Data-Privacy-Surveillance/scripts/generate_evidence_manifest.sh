#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

EVIDENCE_DIR="report/evidence"
MANIFEST_JSON="$EVIDENCE_DIR/manifest.json"
MANIFEST_SHA="$EVIDENCE_DIR/manifest.sha256"

if [ ! -d "$EVIDENCE_DIR" ]; then
  echo "[error] Missing evidence directory: $EVIDENCE_DIR" >&2
  exit 1
fi

tmp_json="$(mktemp)"
> "$tmp_json"

# Build per-file metadata objects.
while IFS= read -r file; do
  rel="${file#${EVIDENCE_DIR}/}"
  sha="$(shasum -a 256 "$file" | awk '{print $1}')"
  size="$(wc -c < "$file" | tr -d ' ')"
  mtime="$(date -r "$file" "+%Y-%m-%dT%H:%M:%S%z")"
  jq -n \
    --arg file "$rel" \
    --arg sha256 "$sha" \
    --arg modified "$mtime" \
    --argjson size_bytes "$size" \
    '{file:$file, sha256:$sha256, size_bytes:$size_bytes, modified_local:$modified}' \
    >> "$tmp_json"
done < <(find "$EVIDENCE_DIR" -maxdepth 1 -type f \
  ! -name "manifest.json" \
  ! -name "manifest.sha256" \
  | sort)

jq -s \
  --arg generated_at "$(date "+%Y-%m-%dT%H:%M:%S%z")" \
  '{generated_at:$generated_at, algorithm:"sha256", files:.}' \
  "$tmp_json" > "$MANIFEST_JSON"

# Hash list format: SHA256  relative/path
> "$MANIFEST_SHA"
while IFS= read -r file; do
  rel="${file#${ROOT_DIR}/}"
  shasum -a 256 "$file" | awk -v rel="$rel" '{print $1"  "rel}' >> "$MANIFEST_SHA"
done < <(find "$EVIDENCE_DIR" -maxdepth 1 -type f \
  ! -name "manifest.sha256" \
  | sort)

rm -f "$tmp_json"

echo "[ok] Wrote $MANIFEST_JSON"
echo "[ok] Wrote $MANIFEST_SHA"
