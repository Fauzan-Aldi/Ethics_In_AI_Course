#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

tmp_hashes="$(mktemp)"
trap 'rm -f "$tmp_hashes"' EXIT

find code report -type f ! -path '*/archive/*' -print0 | xargs -0 shasum > "$tmp_hashes"

dup_hashes="$(awk '{print $1}' "$tmp_hashes" | sort | uniq -d || true)"
if [ -n "$dup_hashes" ]; then
  echo "ERROR: duplicate file hashes found outside archive." >&2
  while IFS= read -r h; do
    [ -n "$h" ] || continue
    echo "HASH $h" >&2
    awk -v hash="$h" '$1==hash{print "  " substr($0,index($0,$2))}' "$tmp_hashes" >&2
  done <<< "$dup_hashes"
  exit 1
fi

echo "Duplicate policy check passed."
