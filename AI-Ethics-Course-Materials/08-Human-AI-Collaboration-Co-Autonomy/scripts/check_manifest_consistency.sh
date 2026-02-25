#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

tmp_new_paths="$(mktemp)"
trap 'rm -f "$tmp_new_paths"' EXIT

check_manifest_file() {
  local manifest="$1"
  local line
  local line_no=1

  while IFS= read -r line; do
    line_no=$((line_no + 1))
    [ -n "$line" ] || continue

    IFS=',' read -r -a parts <<< "$line"
    local n="${#parts[@]}"
    if [ "$n" -lt 6 ]; then
      echo "ERROR: malformed manifest row at $manifest:$line_no" >&2
      return 1
    fi

    local sha="${parts[0]}"
    local new_path="${parts[$((n-4))]}"

    if [ -z "$sha" ] || [ -z "$new_path" ]; then
      echo "ERROR: missing required manifest fields at $manifest:$line_no" >&2
      return 1
    fi

    if [ ! -e "$new_path" ]; then
      echo "ERROR: manifest target missing ($manifest:$line_no): $new_path" >&2
      return 1
    fi

    echo "$new_path" >> "$tmp_new_paths"
  done < <(tail -n +2 "$manifest")
}

check_manifest_file "code/archive/manifest.csv"
check_manifest_file "report/archive/manifest.csv"

while IFS= read -r archive_file; do
  [ -n "$archive_file" ] || continue
  if ! grep -Fxq "$archive_file" "$tmp_new_paths"; then
    echo "ERROR: archive file missing manifest row: $archive_file" >&2
    exit 1
  fi
done < <(find code/archive report/archive -type f ! -name 'manifest.csv' | sort)

echo "Manifest consistency checks passed."
