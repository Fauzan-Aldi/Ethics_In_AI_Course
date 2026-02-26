#!/usr/bin/env python3
"""Validate that the active notebook portfolio is complete and structured."""

from __future__ import annotations

import json
from pathlib import Path

from human_ai_toolkit.contracts import repo_root


EXPECTED_NOTEBOOKS = [
    "human_ai_interaction_paperready_v4.ipynb",
    "human_ai_interaction_assignment.ipynb",
    "human_ai_interaction_advanced_conferencegrade_v3.ipynb",
    "human_ai_interaction_advanced_conferencegrade_v3_bundle.ipynb",
    "human_ai_math_foundations_tutorial.ipynb",
    "human_ai_domain_case_studies_lab.ipynb",
    "human_ai_governance_workflows_tutorial.ipynb",
]


def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    root = repo_root()
    nb_dir = root / "code" / "notebooks" / "human_ai"

    missing = [name for name in EXPECTED_NOTEBOOKS if not (nb_dir / name).exists()]
    if missing:
        for name in missing:
            print(f"ERROR: missing notebook: {nb_dir / name}")
        return 1

    for name in EXPECTED_NOTEBOOKS:
        path = nb_dir / name
        nb = _load(path)
        cells = nb.get("cells", [])
        code_cells = sum(1 for c in cells if c.get("cell_type") == "code")
        markdown_cells = sum(1 for c in cells if c.get("cell_type") == "markdown")

        min_cells = 50 if name == "human_ai_interaction_paperready_v4.ipynb" else 10
        if len(cells) < min_cells:
            print(f"ERROR: notebook has too few cells ({len(cells)}<{min_cells}): {path}")
            return 1
        if code_cells < 4:
            print(f"ERROR: notebook has too few code cells ({code_cells}<4): {path}")
            return 1
        if markdown_cells < 3:
            print(f"ERROR: notebook has too few markdown cells ({markdown_cells}<3): {path}")
            return 1

    print("Notebook inventory checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
