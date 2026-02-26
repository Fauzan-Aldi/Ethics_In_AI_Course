#!/usr/bin/env python3
"""Generate quantitative worked examples and domain case-study outputs."""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from human_ai_toolkit.case_studies import default_case_studies, evaluate_all_case_studies
from human_ai_toolkit.contracts import ANALYSIS_ARTIFACT_DIR, repo_root
from human_ai_toolkit.metrics import (
    binary_classification_metrics,
    calibration_hoeffding_bound,
    expected_calibration_error,
)
from human_ai_toolkit.pac_bayes import pac_bayes_summary
from human_ai_toolkit.thresholds import neyman_pearson_threshold, threshold_predictions


def _write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        raise ValueError(f"No rows to write for {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    headers = list(rows[0].keys())
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def _metric_worked_examples() -> list[dict]:
    labels = np.asarray([1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0], dtype=int)
    scores = np.asarray([0.96, 0.89, 0.77, 0.74, 0.66, 0.57, 0.52, 0.49, 0.42, 0.33, 0.28, 0.16], dtype=float)

    rows: list[dict] = []
    for threshold in [0.25, 0.4, 0.5, 0.7, 0.85]:
        preds = threshold_predictions(scores, threshold)
        metrics = binary_classification_metrics(labels, preds)
        rows.append(
            {
                "threshold": threshold,
                "accuracy": round(metrics["accuracy"], 6),
                "precision": round(metrics["precision"], 6),
                "recall": round(metrics["recall"], 6),
                "fpr": round(metrics["fpr"], 6),
                "fnr": round(metrics["fnr"], 6),
                "f1": round(metrics["f_beta"], 6),
                "tp": int(metrics["tp"]),
                "tn": int(metrics["tn"]),
                "fp": int(metrics["fp"]),
                "fn": int(metrics["fn"]),
                "ece_5bin": round(expected_calibration_error(labels, scores, n_bins=5), 6),
                "calibration_95pct_bound": round(calibration_hoeffding_bound(len(labels), delta=0.05), 6),
            }
        )
    return rows


def _threshold_examples() -> list[dict]:
    rows: list[dict] = []
    healthcare = next(case for case in default_case_studies() if case.domain == "healthcare")
    for alpha in [0.02, 0.05, 0.1, 0.15, 0.2, 0.25]:
        result = neyman_pearson_threshold(healthcare.scores, healthcare.labels, alpha=alpha)
        rows.append(
            {
                "domain": healthcare.domain,
                "alpha": alpha,
                "selected_threshold": round(result.threshold, 6),
                "recall": round(result.recall, 6),
                "fpr": round(result.fpr, 6),
                "f1": round(result.f1, 6),
            }
        )
    return rows


def _pac_bayes_examples() -> list[dict]:
    rows: list[dict] = []
    grid = [
        (0.08, 0.2, 250),
        (0.08, 0.5, 250),
        (0.12, 0.2, 500),
        (0.12, 0.5, 500),
        (0.15, 0.9, 1000),
    ]
    for empirical_risk, kl_qp, n in grid:
        summary = pac_bayes_summary(empirical_risk=empirical_risk, kl_qp=kl_qp, n_samples=n, delta=0.05)
        rows.append(
            {
                "empirical_risk": summary["empirical_risk"],
                "kl_qp": summary["kl_qp"],
                "n_samples": summary["n_samples"],
                "delta": summary["delta"],
                "mcallester_bound": round(summary["mcallester_bound"], 6),
                "seeger_bound": round(summary["seeger_bound"], 6),
            }
        )
    return rows


def _domain_governance_markdown(case_rows: list[dict]) -> str:
    lines: list[str] = []
    lines.append("# Domain Governance Checklist")
    lines.append("")
    lines.append("## Audit Artifacts")
    lines.append("")
    lines.append("| domain | required_artifacts | review_cadence |")
    lines.append("|---|---|---|")
    for row in case_rows:
        domain = row["domain"]
        artifacts = "risk_register; model_card; data_lineage; incident_log; threshold_decision_record"
        cadence = "weekly" if domain in {"healthcare", "autonomous_vehicles", "biometric_id"} else "biweekly"
        lines.append(f"| {domain} | {artifacts} | {cadence} |")

    lines.append("")
    lines.append("## Standards Mapping")
    lines.append("")
    lines.append("| control_area | baseline_standard | evidence |")
    lines.append("|---|---|---|")
    lines.append("| risk_management | NIST AI RMF (Map/Measure/Manage) | risk register + mitigation signoff |")
    lines.append("| lifecycle_governance | ISO/IEC 42001 | change-control log + internal audit trail |")
    lines.append("| domain_risk_analysis | ISO/IEC 23894 | hazard/failure mode table + residual risk memo |")
    lines.append("| privacy_data_controls | GDPR principles + OECD AI principles | DPIA + retention policy + access logs |")
    lines.append("| high_risk_deployment | EU AI Act (high-risk obligations) | conformity checklist + human oversight playbook |")

    lines.append("")
    lines.append("## Compliance Workflow")
    lines.append("")
    lines.append("1. Ingest data and run pre-deployment quality/fairness checks.")
    lines.append("2. Calibrate model probabilities and record calibration bounds.")
    lines.append("3. Select threshold using documented Neyman-Pearson constraints by domain.")
    lines.append("4. Run human override drills and log autonomy/regret outcomes.")
    lines.append("5. Produce release packet (model card, audit artifacts, approvals).")
    lines.append("6. Monitor incidents, drift, and trigger rollback when controls fail.")
    lines.append("")

    return "\n".join(lines)


def main() -> int:
    root = repo_root()
    output_dir = root / ANALYSIS_ARTIFACT_DIR
    output_dir.mkdir(parents=True, exist_ok=True)

    domain_rows = evaluate_all_case_studies(alpha=0.1)
    metric_rows = _metric_worked_examples()
    threshold_rows = _threshold_examples()
    pac_rows = _pac_bayes_examples()

    _write_csv(output_dir / "domain_case_studies_summary.csv", domain_rows)
    _write_csv(output_dir / "metric_worked_examples.csv", metric_rows)
    _write_csv(output_dir / "threshold_selection_examples.csv", threshold_rows)
    _write_csv(output_dir / "pac_bayes_examples.csv", pac_rows)

    governance_md = _domain_governance_markdown(domain_rows)
    (output_dir / "domain_governance_checklist.md").write_text(governance_md + "\n", encoding="utf-8")

    print(f"Generated worked examples in {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
