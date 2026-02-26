import json
import os
import sys
from pathlib import Path

NOTEBOOK = Path(__file__).resolve().parents[1] / "code" / "AI_at_Scale_Assignment.ipynb"
CODE_DIR = NOTEBOOK.parent


def display(*args, **kwargs):
    # Jupyter display shim for script execution
    pass


def main():
    if not NOTEBOOK.exists():
        raise FileNotFoundError(f"Notebook not found: {NOTEBOOK}")

    with NOTEBOOK.open() as f:
        nb = json.load(f)

    os.chdir(CODE_DIR)

    env = {
        "__name__": "__main__",
        "display": display,
    }

    for idx, cell in enumerate(nb.get("cells", [])):
        if cell.get("cell_type") != "code":
            continue
        src = "".join(cell.get("source", []))
        if not src.strip():
            continue
        try:
            exec(compile(src, f"cell_{idx}", "exec"), env, env)
        except Exception as exc:
            print(f"Error executing cell {idx}: {exc}")
            raise


if __name__ == "__main__":
    main()
