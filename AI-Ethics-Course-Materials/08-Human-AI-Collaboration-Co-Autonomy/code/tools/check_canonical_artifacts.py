#!/usr/bin/env python3
"""Validate canonical code artifacts and derived analysis files."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from human_ai_toolkit.contracts import (
    ANALYSIS_ARTIFACT_DIR,
    CANONICAL_ARTIFACT_DIR,
    CANONICAL_EXECUTED_NOTEBOOK,
    REQUIRED_ANALYSIS_ARTIFACTS,
    REQUIRED_CANONICAL_ARTIFACTS,
    repo_root,
)


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _validate_csv(path: Path) -> None:
    with path.open("r", encoding="utf-8") as handle:
        reader = csv.reader(handle)
        rows = list(reader)
    if len(rows) < 2:
        raise ValueError(f"CSV must contain header and at least one row: {path}")


def _validate_tex(path: Path) -> None:
    content = path.read_text(encoding="utf-8").strip()
    if not content:
        raise ValueError(f"TeX file is empty: {path}")
    if "\\" not in content:
        raise ValueError(f"TeX file does not appear to contain TeX markup: {path}")


def _validate_png(path: Path) -> None:
    with path.open("rb") as handle:
        header = handle.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        raise ValueError(f"Invalid PNG signature: {path}")


def _validate_non_empty(path: Path) -> None:
    if path.stat().st_size <= 0:
        raise ValueError(f"File is empty: {path}")


def _validate_file(path: Path) -> None:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        _validate_csv(path)
    elif suffix == ".tex":
        _validate_tex(path)
    elif suffix == ".png":
        _validate_png(path)
    elif suffix in {".md", ".ipynb"}:
        _validate_non_empty(path)
    else:
        _validate_non_empty(path)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate canonical code artifacts.")
    parser.add_argument("--no-analysis", action="store_true", help="skip derived analysis artifact checks")
    args = parser.parse_args()

    root = repo_root()
    missing: list[Path] = []

    for rel in REQUIRED_CANONICAL_ARTIFACTS:
        path = root / CANONICAL_ARTIFACT_DIR / rel
        if not path.exists():
            missing.append(path)
            continue
        _validate_file(path)

    executed = root / CANONICAL_EXECUTED_NOTEBOOK
    if not executed.exists():
        missing.append(executed)
    else:
        _validate_file(executed)

    if not args.no_analysis:
        for rel in REQUIRED_ANALYSIS_ARTIFACTS:
            path = root / ANALYSIS_ARTIFACT_DIR / rel
            if not path.exists():
                missing.append(path)
                continue
            _validate_file(path)

    if missing:
        for item in missing:
            print(f"ERROR: missing required artifact: {item}")
        return 1

    print("Canonical artifact checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
