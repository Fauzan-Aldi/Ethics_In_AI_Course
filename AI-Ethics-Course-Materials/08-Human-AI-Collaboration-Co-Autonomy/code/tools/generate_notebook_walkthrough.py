#!/usr/bin/env python3
"""Generate code-level walkthroughs mapped to notebook cells."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
from pathlib import Path

from human_ai_toolkit.contracts import repo_root


NOTEBOOKS_DIR = Path("code/notebooks/human_ai")
OUTPUT_DIR = Path("code/docs/notebooks")


def _text(cell: dict) -> str:
    source = cell.get("source", "")
    if isinstance(source, list):
        return "".join(source)
    return str(source)


def _sanitize(text: str, max_len: int = 140) -> str:
    clean = re.sub(r"\s+", " ", text.strip())
    clean = clean.replace("|", "\\|")
    if len(clean) > max_len:
        clean = clean[: max_len - 3] + "..."
    return clean or "-"


def _extract_symbols(code: str) -> str:
    defs = re.findall(r"^\s*def\s+([A-Za-z_]\w*)\s*\(", code, flags=re.MULTILINE)
    classes = re.findall(r"^\s*class\s+([A-Za-z_]\w*)\s*[:\(]", code, flags=re.MULTILINE)
    assigns = re.findall(r"^\s*([A-Za-z_]\w*)\s*=", code, flags=re.MULTILINE)

    symbols: list[str] = []
    symbols.extend([f"def:{name}" for name in defs[:3]])
    symbols.extend([f"class:{name}" for name in classes[:2]])
    for name in assigns:
        marker = f"var:{name}"
        if marker not in symbols:
            symbols.append(marker)
        if len(symbols) >= 6:
            break

    return ", ".join(symbols) if symbols else "-"


def _summarize_cell(cell: dict) -> str:
    cell_type = cell.get("cell_type", "unknown")
    src = _text(cell)
    lines = [ln.strip() for ln in src.splitlines() if ln.strip()]
    if not lines:
        return "empty cell"

    if cell_type == "markdown":
        first = re.sub(r"^[#>*`\-\d\.\s]+", "", lines[0])
        return _sanitize(first)

    symbols = _extract_symbols(src)
    if symbols != "-":
        return _sanitize(f"Defines {symbols}")

    return _sanitize(lines[0])


def _write_walkthrough(notebook_path: Path, output_path: Path) -> None:
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    cells = notebook.get("cells", [])

    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
    lines: list[str] = []
    lines.append(f"# Notebook Cell Walkthrough: {notebook_path.name}")
    lines.append("")
    lines.append(f"Generated: `{now}`")
    lines.append("")
    lines.append("| cell | type | lines | key_symbols | walkthrough |")
    lines.append("|---:|---|---:|---|---|")

    for idx, cell in enumerate(cells):
        src = _text(cell)
        cell_type = cell.get("cell_type", "unknown")
        line_count = len(src.splitlines()) if src else 0
        key_symbols = _extract_symbols(src) if cell_type == "code" else "-"
        summary = _summarize_cell(cell)
        lines.append(f"| {idx} | {cell_type} | {line_count} | {_sanitize(key_symbols)} | {summary} |")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate notebook cell walkthrough markdown files.")
    parser.add_argument("--single", help="optional single notebook filename", default="")
    args = parser.parse_args()

    root = repo_root()
    notebooks_dir = root / NOTEBOOKS_DIR
    output_dir = root / OUTPUT_DIR

    if args.single:
        notebooks = [notebooks_dir / args.single]
    else:
        notebooks = sorted(notebooks_dir.glob("*.ipynb"))

    created: list[Path] = []
    for nb in notebooks:
        if not nb.exists():
            raise FileNotFoundError(f"Notebook not found: {nb}")
        out = output_dir / f"{nb.stem}_cell_walkthrough.md"
        _write_walkthrough(nb, out)
        created.append(out)

    index_lines = ["# Notebook Walkthrough Index", ""]
    for path in created:
        index_lines.append(f"- `{path.name}`")
    (output_dir / "index.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")

    print(f"Generated {len(created)} notebook walkthrough files in {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
