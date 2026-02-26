#!/usr/bin/env python3
"""Generate quantitative worked examples and domain case-study outputs."""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from human_ai_toolkit.case_studies import default_case_studies, evaluate_all_case_studies
from human_ai_toolkit.contracts import ANALYSIS_ARTIFACT_DIR, repo_root
from human_ai_toolkit.fairness import bootstrap_gap_ci, fairness_summary, subgroup_metrics
from human_ai_toolkit.governance import (
    ReleaseGateThresholds,
    compliance_workflow_steps,
    escalation_decision,
    evaluate_release_gates,
    incident_severity,
)
from human_ai_toolkit.metrics import (
    binary_classification_metrics,
    calibration_hoeffding_bound,
    expected_calibration_error,
)
from human_ai_toolkit.ope import ope_summary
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


def _fairness_examples() -> tuple[list[dict], list[dict]]:
    labels = np.asarray(
        [1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
        dtype=int,
    )
    probabilities = np.asarray(
        [0.91, 0.82, 0.66, 0.54, 0.79, 0.51, 0.75, 0.44, 0.69, 0.40, 0.84, 0.35, 0.73, 0.33, 0.68, 0.29, 0.61, 0.27, 0.57, 0.22],
        dtype=float,
    )
    groups = np.asarray(
        [
            "group_a",
            "group_a",
            "group_a",
            "group_a",
            "group_a",
            "group_a",
            "group_a",
            "group_a",
            "group_a",
            "group_a",
            "group_b",
            "group_b",
            "group_b",
            "group_b",
            "group_b",
            "group_b",
            "group_b",
            "group_b",
            "group_b",
            "group_b",
        ]
    )

    configs = {
        "threshold_0_50": (probabilities >= 0.50).astype(int),
        "threshold_0_65": (probabilities >= 0.65).astype(int),
    }

    summary_rows: list[dict] = []
    group_rows: list[dict] = []

    for name, preds in configs.items():
        summary = fairness_summary(labels, preds, probabilities, groups)
        ci = bootstrap_gap_ci(
            labels,
            preds,
            probabilities,
            groups,
            metric="equalized_odds_max_gap",
            n_bootstrap=300,
            alpha=0.05,
            seed=11,
        )
        summary_rows.append(
            {
                "scenario": name,
                **{k: round(v, 6) for k, v in summary.items()},
                "eq_odds_gap_ci_lower": round(ci["ci_lower"], 6),
                "eq_odds_gap_ci_upper": round(ci["ci_upper"], 6),
            }
        )

        for gm in subgroup_metrics(labels, preds, groups):
            row = gm.as_dict()
            group_rows.append(
                {
                    "scenario": name,
                    "group": row["group"],
                    "support": row["support"],
                    "prevalence": round(row["prevalence"], 6),
                    "selection_rate": round(row["selection_rate"], 6),
                    "precision": round(row["precision"], 6),
                    "recall": round(row["recall"], 6),
                    "fpr": round(row["fpr"], 6),
                    "fnr": round(row["fnr"], 6),
                }
            )

    return summary_rows, group_rows


def _ope_examples() -> list[dict]:
    rewards = np.asarray([1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1], dtype=float)
    logging_propensity = np.asarray([0.70, 0.65, 0.60, 0.80, 0.55, 0.58, 0.62, 0.59, 0.61, 0.64, 0.57, 0.66], dtype=float)
    target_propensity = np.asarray([0.88, 0.40, 0.82, 0.85, 0.35, 0.45, 0.78, 0.42, 0.81, 0.79, 0.33, 0.83], dtype=float)
    q_hat = np.asarray([0.80, 0.30, 0.75, 0.77, 0.28, 0.31, 0.71, 0.33, 0.76, 0.74, 0.27, 0.79], dtype=float)

    rows: list[dict] = []
    for clip in [None, 10.0, 5.0, 2.0, 1.5]:
        summary = ope_summary(
            rewards,
            q_hat,
            logging_propensity,
            target_propensity,
            clip=clip,
        ).as_dict()
        rows.append(
            {
                "clip": "none" if clip is None else clip,
                "ips": round(summary["ips"], 6),
                "snips": round(summary["snips"], 6),
                "dr": round(summary["dr"], 6),
                "ess": round(summary["ess"], 6),
                "mean_weight": round(summary["mean_weight"], 6),
                "max_weight": round(summary["max_weight"], 6),
            }
        )

    return rows


def _governance_examples() -> list[dict]:
    thresholds = ReleaseGateThresholds()

    scenarios = {
        "safe_candidate": {
            "harm_rate": 0.10,
            "worst_group_harm": 0.12,
            "regret_rate_increase": 0.011,
            "review_utilization": 0.72,
            "group_ece_gap": 0.046,
        },
        "utility_push_candidate": {
            "harm_rate": 0.138,
            "worst_group_harm": 0.169,
            "regret_rate_increase": 0.028,
            "review_utilization": 0.78,
            "group_ece_gap": 0.091,
        },
        "ops_overloaded_candidate": {
            "harm_rate": 0.113,
            "worst_group_harm": 0.149,
            "regret_rate_increase": 0.016,
            "review_utilization": 0.93,
            "group_ece_gap": 0.063,
        },
    }

    rows: list[dict] = []
    for name, metrics in scenarios.items():
        gate = evaluate_release_gates(metrics, thresholds=thresholds)
        severity = incident_severity(
            metrics["harm_rate"],
            metrics["worst_group_harm"],
            metrics["review_utilization"],
        )
        routing = escalation_decision(
            risk_probability=metrics["harm_rate"] + metrics["worst_group_harm"] / 2.0,
            uncertainty=metrics["group_ece_gap"],
            vulnerable_cohort=True,
            domain="healthcare",
        )
        rows.append(
            {
                "scenario": name,
                "release_passed": int(bool(gate["passed"])),
                "failed_gates": ";".join(gate["failed_gates"]),
                "incident_severity": severity,
                "escalation_decision": routing,
                **{k: round(v, 6) for k, v in metrics.items()},
            }
        )

    return rows


def _compliance_workflow_rows() -> list[dict]:
    return compliance_workflow_steps()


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
    fairness_rows, fairness_group_rows = _fairness_examples()
    ope_rows = _ope_examples()
    gate_rows = _governance_examples()
    workflow_rows = _compliance_workflow_rows()

    _write_csv(output_dir / "domain_case_studies_summary.csv", domain_rows)
    _write_csv(output_dir / "metric_worked_examples.csv", metric_rows)
    _write_csv(output_dir / "threshold_selection_examples.csv", threshold_rows)
    _write_csv(output_dir / "pac_bayes_examples.csv", pac_rows)
    _write_csv(output_dir / "fairness_worked_examples.csv", fairness_rows)
    _write_csv(output_dir / "fairness_group_metrics.csv", fairness_group_rows)
    _write_csv(output_dir / "ope_worked_examples.csv", ope_rows)
    _write_csv(output_dir / "governance_gate_examples.csv", gate_rows)
    _write_csv(output_dir / "compliance_workflow_examples.csv", workflow_rows)

    governance_md = _domain_governance_markdown(domain_rows)
    (output_dir / "domain_governance_checklist.md").write_text(governance_md + "\n", encoding="utf-8")

    print(f"Generated worked examples in {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
