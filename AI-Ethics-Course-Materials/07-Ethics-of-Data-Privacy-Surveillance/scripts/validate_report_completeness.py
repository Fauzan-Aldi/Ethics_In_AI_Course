#!/usr/bin/env python3
"""Validate IEEE report completeness and structural coverage."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
MAIN_TEX = ROOT / "report" / "ieee" / "main.tex"
PDF_PATH = ROOT / "report" / "ieee" / "output" / "Accountability_Frameworks_AI_IEEE_Report.pdf"

MIN_PAGES = 20
MIN_SECTION_COUNT = 20

REQUIRED_SECTION_KEYWORDS = [
    "Introduction",
    "Regulatory",
    "Ethics of Privacy",
    "Data Governance",
    "Fairness",
    "Monitoring",
    "Compliance",
    "Deployment",
    "Conclusion",
]


class ValidationError(Exception):
    pass


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except Exception as exc:
        raise ValidationError(f"Unable to read {path}: {exc}") from exc


def parse_sections(tex: str) -> list[str]:
    return re.findall(r"\\section\{([^}]*)\}", tex)


def page_count_from_pdfinfo(pdf_path: Path) -> int | None:
    try:
        result = subprocess.run(
            ["pdfinfo", str(pdf_path)],
            check=True,
            capture_output=True,
            text=True,
        )
    except Exception:
        return None

    match = re.search(r"^Pages:\s+(\d+)\s*$", result.stdout, flags=re.MULTILINE)
    if match:
        return int(match.group(1))
    return None


def page_count_from_pdf_bytes(pdf_path: Path) -> int | None:
    # Fallback for environments without pdfinfo.
    # Uses page tree /Count value; adequate for single-document validation.
    data = pdf_path.read_bytes()
    candidates = re.findall(rb"/Type\s*/Pages\b[\s\S]{0,400}?/Count\s+(\d+)", data)
    if not candidates:
        return None
    return max(int(x) for x in candidates)


def get_page_count(pdf_path: Path) -> int:
    count = page_count_from_pdfinfo(pdf_path)
    if count is not None:
        return count
    count = page_count_from_pdf_bytes(pdf_path)
    if count is not None:
        return count
    raise ValidationError("Unable to determine PDF page count (pdfinfo unavailable and fallback parse failed)")


def validate() -> None:
    assert_true(MAIN_TEX.is_file(), f"Missing LaTeX source: {MAIN_TEX}")
    assert_true(PDF_PATH.is_file(), f"Missing final report PDF: {PDF_PATH}")

    tex = read_text(MAIN_TEX)
    sections = parse_sections(tex)
    assert_true(len(sections) >= MIN_SECTION_COUNT, f"Report has too few sections ({len(sections)} < {MIN_SECTION_COUNT})")
    assert_true(r"\begin{thebibliography}" in tex, "Report missing bibliography section")

    joined = " || ".join(sections).lower()
    missing_keywords = [kw for kw in REQUIRED_SECTION_KEYWORDS if kw.lower() not in joined]
    assert_true(not missing_keywords, f"Missing required section themes: {missing_keywords}")

    pages = get_page_count(PDF_PATH)
    assert_true(pages >= MIN_PAGES, f"Report too short: {pages} pages (minimum required: {MIN_PAGES})")

    print(f"[ok] Report completeness validation passed (pages={pages}, sections={len(sections)})")


def main() -> int:
    try:
        validate()
        return 0
    except ValidationError as exc:
        print(f"[fail] {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

