#!/usr/bin/env python3
"""Validate canonical notebook structure and execution contract."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from human_ai_toolkit.contracts import (
    CANONICAL_EXECUTED_NOTEBOOK,
    CANONICAL_NOTEBOOK,
    REQUIRED_NOTEBOOK_ANCHORS,
    repo_root,
)


def _load_notebook(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if "cells" not in data or not isinstance(data["cells"], list):
        raise ValueError(f"Invalid notebook schema (missing cells): {path}")
    return data


def _cell_text(cell: dict) -> str:
    src = cell.get("source", "")
    if isinstance(src, list):
        return "".join(src)
    return str(src)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check canonical notebook contract.")
    parser.add_argument("--min-cells", type=int, default=50)
    parser.add_argument("--min-code-cells", type=int, default=20)
    parser.add_argument("--min-markdown-cells", type=int, default=20)
    args = parser.parse_args()

    root = repo_root()
    source_path = root / CANONICAL_NOTEBOOK
    executed_path = root / CANONICAL_EXECUTED_NOTEBOOK

    if not source_path.exists():
        print(f"ERROR: canonical source notebook missing: {source_path}")
        return 1

    source_nb = _load_notebook(source_path)
    source_cells = source_nb["cells"]
    code_cells = sum(1 for c in source_cells if c.get("cell_type") == "code")
    markdown_cells = sum(1 for c in source_cells if c.get("cell_type") == "markdown")

    if len(source_cells) < args.min_cells:
        print(f"ERROR: notebook has too few cells ({len(source_cells)} < {args.min_cells})")
        return 1
    if code_cells < args.min_code_cells:
        print(f"ERROR: notebook has too few code cells ({code_cells} < {args.min_code_cells})")
        return 1
    if markdown_cells < args.min_markdown_cells:
        print(
            f"ERROR: notebook has too few markdown cells ({markdown_cells} < {args.min_markdown_cells})"
        )
        return 1

    markdown_blob = "\n".join(_cell_text(c) for c in source_cells if c.get("cell_type") == "markdown").lower()
    missing_anchors = [anchor for anchor in REQUIRED_NOTEBOOK_ANCHORS if anchor.lower() not in markdown_blob]
    if missing_anchors:
        print("ERROR: notebook is missing required anchors:")
        for anchor in missing_anchors:
            print(f"  - {anchor}")
        return 1

    if not executed_path.exists():
        print(f"ERROR: executed notebook missing: {executed_path}")
        return 1

    executed_nb = _load_notebook(executed_path)
    executed_cells = executed_nb["cells"]

    if len(executed_cells) != len(source_cells):
        print(
            "ERROR: executed notebook cell count differs from source "
            f"({len(executed_cells)} != {len(source_cells)})"
        )
        return 1

    fallback = (
        executed_nb.get("metadata", {})
        .get("execution_fallback", {})
        .get("used", False)
    )
    if fallback:
        print("WARNING: execution fallback metadata detected in executed notebook.")

    print("Notebook contract checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
