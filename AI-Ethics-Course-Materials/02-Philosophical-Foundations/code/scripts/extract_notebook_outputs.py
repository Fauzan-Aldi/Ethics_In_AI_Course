#!/usr/bin/env python3
"""Extract embedded PNG outputs from the solution notebook.

This script does NOT execute the notebook. It only reads stored outputs and
writes deterministic figure files into report/figures.
"""

from __future__ import annotations

import base64
import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
NOTEBOOK_PATH = REPO_ROOT / "code" / "notebooks" / "AI_Ethics_Assignment_PartII_Alignment_solution.ipynb"
FIG_DIR = REPO_ROOT / "report" / "figures"

# Cell index -> list of output filenames in order
CELL_IMAGE_MAP = {
    13: ["training_curves.png"],
    34: ["pareto_tradeoffs.png"],
    38: ["shift_generalization.png"],
    42: ["offswitch_p0_2.png", "offswitch_p0_5.png", "offswitch_p0_8.png"],
}


def _load_notebook(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def extract_images(nb: dict) -> list[Path]:
    written: list[Path] = []
    for cell_idx, out_names in CELL_IMAGE_MAP.items():
        if cell_idx >= len(nb.get("cells", [])):
            raise ValueError(f"Notebook missing expected cell index {cell_idx}.")
        cell = nb["cells"][cell_idx]
        images: list[str] = []
        for output in cell.get("outputs", []):
            data = output.get("data", {})
            if "image/png" in data:
                images.append(data["image/png"])
        if len(images) != len(out_names):
            raise ValueError(
                f"Cell {cell_idx} has {len(images)} PNG outputs; expected {len(out_names)}."
            )
        for img_b64, name in zip(images, out_names):
            out_path = FIG_DIR / name
            out_path.write_bytes(base64.b64decode(img_b64))
            written.append(out_path)
    return written


def main() -> None:
    if not NOTEBOOK_PATH.exists():
        raise FileNotFoundError(f"Notebook not found: {NOTEBOOK_PATH}")
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    nb = _load_notebook(NOTEBOOK_PATH)
    written = extract_images(nb)
    for path in written:
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
