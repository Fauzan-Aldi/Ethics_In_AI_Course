#!/usr/bin/env python3
"""Semantic validation for canonical evidence artifacts."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "report" / "evidence"


class ValidationError(Exception):
    pass


def read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text())
    except Exception as exc:
        raise ValidationError(f"Invalid JSON at {path}: {exc}") from exc


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def check_required_files() -> list[Path]:
    required = [
        "AIA.json",
        "model_registry.json",
        "logging_schema.json",
        "compliance_mapping.csv",
        "governance_raci.csv",
        "inference_logs.csv",
        "manifest.json",
        "manifest.sha256",
        "README.md",
    ]
    missing = [f for f in required if not (EVIDENCE / f).is_file()]
    assert_true(not missing, f"Missing required evidence files: {missing}")
    return [EVIDENCE / f for f in required]


def check_aia() -> None:
    aia = read_json(EVIDENCE / "AIA.json")
    required_top = [
        "system_identification",
        "decision_context",
        "data_governance",
        "affected_groups",
        "risk_analysis",
        "testing_summary",
        "monitoring_plan",
        "incident_protocol",
        "accountability_signoffs",
        "eu_fria_addendum",
    ]
    missing = [k for k in required_top if k not in aia]
    assert_true(not missing, f"AIA.json missing required top-level keys: {missing}")
    risks = aia.get("risk_analysis", [])
    assert_true(isinstance(risks, list) and len(risks) >= 4, "AIA risk_analysis must include at least 4 entries")


def check_model_registry() -> None:
    reg = read_json(EVIDENCE / "model_registry.json")
    for key in ["system_id", "model_version", "data_hash", "code_hash", "validation_metrics"]:
        assert_true(key in reg, f"model_registry.json missing key: {key}")
    code_hash = str(reg.get("code_hash", ""))
    assert_true("TODO" not in code_hash and code_hash.strip() != "", "model_registry code_hash must be resolved")


def check_logging_schema() -> None:
    schema = read_json(EVIDENCE / "logging_schema.json")
    fields = schema.get("fields", [])
    assert_true(isinstance(fields, list) and len(fields) >= 10, "logging_schema fields must contain at least 10 entries")
    names = {f.get("name") for f in fields if isinstance(f, dict)}
    for required in ["timestamp_utc", "request_id", "system_id", "model_version", "decision"]:
        assert_true(required in names, f"logging_schema missing required field: {required}")


def count_csv_rows(path: Path) -> int:
    with path.open(newline="") as f:
        return sum(1 for _ in csv.reader(f))


def check_csv_min_rows() -> None:
    assert_true(count_csv_rows(EVIDENCE / "compliance_mapping.csv") >= 10, "compliance_mapping.csv must have >= 10 rows including header")
    assert_true(count_csv_rows(EVIDENCE / "governance_raci.csv") >= 10, "governance_raci.csv must have >= 10 rows including header")
    assert_true(count_csv_rows(EVIDENCE / "inference_logs.csv") >= 10, "inference_logs.csv must have >= 10 rows including header")


def check_manifest_references() -> None:
    manifest = read_json(EVIDENCE / "manifest.json")
    files = manifest.get("files", [])
    assert_true(isinstance(files, list) and len(files) > 0, "manifest.json files list is empty")
    listed = {item.get("file") for item in files if isinstance(item, dict)}

    expected = {
        p.name
        for p in EVIDENCE.iterdir()
        if p.is_file() and p.name not in {"manifest.json", "manifest.sha256"}
    }

    missing = sorted(expected - listed)
    assert_true(not missing, f"manifest.json missing entries for files: {missing}")


def check_report_pdf() -> None:
    pdf = ROOT / "report" / "ieee" / "output" / "Accountability_Frameworks_AI_IEEE_Report.pdf"
    assert_true(pdf.is_file(), "Final IEEE PDF missing")
    assert_true(pdf.stat().st_size > 50_000, "Final IEEE PDF appears too small; build may be incomplete")


def check_docs() -> None:
    index = ROOT / "docs" / "DELIVERABLE_INDEX.md"
    gates = ROOT / "docs" / "QUALITY_GATES.md"
    assert_true(index.is_file(), "Missing docs/DELIVERABLE_INDEX.md")
    assert_true(gates.is_file(), "Missing docs/QUALITY_GATES.md")


def main() -> int:
    try:
        check_required_files()
        check_aia()
        check_model_registry()
        check_logging_schema()
        check_csv_min_rows()
        check_manifest_references()
        check_report_pdf()
        check_docs()
        print("[ok] Evidence content validation passed")
        return 0
    except ValidationError as exc:
        print(f"[fail] {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
