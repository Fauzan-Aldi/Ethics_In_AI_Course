from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

import joblib
import numpy as np
import pandas as pd

from .config import PROTECTED_GROUPS, TARGET_COLUMN, PipelineConfig
from .data import generate_hiringassist_data, split_dataset
from .fairness import fairness_gaps, fairness_table, threshold_search
from .governance import aia_summary, write_dataframe, write_json, write_markdown_summary
from .metrics import classification_metrics
from .modeling import model_summary_dict, predict_label, predict_proba, train_baseline
from .monitoring import monitoring_snapshot
from .operations import deployment_gate_check, incident_ticket_template
from .robustness import run_robustness_suite


def _format_json(payload: Dict[str, object]) -> str:
    return json.dumps(payload, indent=2)


def _build_model_card(
    baseline_metrics: Dict[str, float],
    mitigated_metrics: Dict[str, float],
    baseline_gaps: Dict[str, float],
    mitigated_gaps: Dict[str, float],
    baseline_threshold: float,
    mitigated_threshold: float,
) -> str:
    return "\n".join(
        [
            "# Model Card - HiringAssist Complete Pipeline",
            "",
            "## Intended use",
            "Decision support for recruiter review. Not for autonomous acceptance/rejection.",
            "",
            "## Baseline threshold",
            f"- Threshold: {baseline_threshold:.3f}",
            "",
            "## Mitigated threshold",
            f"- Threshold: {mitigated_threshold:.3f}",
            "",
            "## Baseline metrics",
            "```json",
            _format_json(baseline_metrics),
            "```",
            "",
            "## Mitigated metrics",
            "```json",
            _format_json(mitigated_metrics),
            "```",
            "",
            "## Baseline fairness gaps",
            "```json",
            _format_json(baseline_gaps),
            "```",
            "",
            "## Mitigated fairness gaps",
            "```json",
            _format_json(mitigated_gaps),
            "```",
            "",
            "## Governance notes",
            "- Always validate drift and subgroup trends before release.",
            "- Keep incident playbook active; unresolved high-severity risks block deployment.",
            "- Re-run fairness and calibration checks on every data or threshold update.",
            "",
        ]
    )


def _build_pipeline_summary(
    cfg: PipelineConfig,
    dataset_overview: Dict[str, object],
    baseline_metrics: Dict[str, float],
    mitigated_metrics: Dict[str, float],
    baseline_gaps: Dict[str, float],
    mitigated_gaps: Dict[str, float],
    baseline_threshold: float,
    mitigated_threshold: float,
) -> str:
    return "\n".join(
        [
            "# Complete Pipeline Summary",
            "",
            "## Scope",
            "End-to-end accountability pipeline covering data, model, fairness, robustness, monitoring, and governance outputs.",
            "",
            "## Dataset overview",
            "```json",
            _format_json(dataset_overview),
            "```",
            "",
            "## Threshold policy",
            f"- Baseline threshold: {baseline_threshold:.3f}",
            f"- Mitigated threshold: {mitigated_threshold:.3f}",
            "",
            "## Baseline metrics",
            "```json",
            _format_json(baseline_metrics),
            "```",
            "",
            "## Mitigated metrics",
            "```json",
            _format_json(mitigated_metrics),
            "```",
            "",
            "## Baseline fairness gaps",
            "```json",
            _format_json(baseline_gaps),
            "```",
            "",
            "## Mitigated fairness gaps",
            "```json",
            _format_json(mitigated_gaps),
            "```",
            "",
            "## Completeness checks",
            "- Reproducible seed used.",
            "- Core subgroup metrics exported.",
            "- Robustness suite exported.",
            "- Monitoring drift snapshot exported.",
            "- Governance risk summary exported.",
            "",
            f"Generated with seed={cfg.seed}.",
        ]
    )


def run_complete_pipeline(cfg: PipelineConfig | None = None) -> Dict[str, object]:
    cfg = cfg or PipelineConfig()
    out_dir: Path = cfg.output_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1) Data and splits
    full_df = generate_hiringassist_data(cfg)
    train_df, val_df, test_df = split_dataset(full_df, cfg)

    dataset_overview = {
        "n_rows": int(len(full_df)),
        "split": {
            "train": int(len(train_df)),
            "val": int(len(val_df)),
            "test": int(len(test_df)),
        },
        "target_positive_rate": float(full_df[TARGET_COLUMN].mean()),
        "protected_groups": PROTECTED_GROUPS,
    }

    # 2) Model fitting
    clf = train_baseline(train_df)

    val_proba = predict_proba(clf, val_df)
    test_proba = predict_proba(clf, test_df)

    baseline_threshold = cfg.threshold_baseline
    test_pred_baseline = predict_label(test_proba, baseline_threshold)

    baseline_metrics = classification_metrics(
        y_true=test_df[TARGET_COLUMN].to_numpy(),
        proba=test_proba,
        y_pred=test_pred_baseline,
    )

    test_eval_baseline = test_df.copy()
    test_eval_baseline["proba"] = test_proba
    test_eval_baseline["pred"] = test_pred_baseline

    fairness_baseline = fairness_table(
        test_eval_baseline,
        label_col=TARGET_COLUMN,
        pred_col="pred",
        proba_col="proba",
    )
    baseline_gaps = fairness_gaps(fairness_baseline)

    # 3) Validation threshold search for mitigation
    val_eval = val_df.copy()
    val_eval["proba"] = val_proba

    mitigated_threshold, threshold_grid = threshold_search(
        val_eval,
        proba_col="proba",
        label_col=TARGET_COLUMN,
        fairness_weight=cfg.fairness_weight,
        utility_weight=cfg.utility_weight,
    )

    test_pred_mitigated = predict_label(test_proba, mitigated_threshold)
    mitigated_metrics = classification_metrics(
        y_true=test_df[TARGET_COLUMN].to_numpy(),
        proba=test_proba,
        y_pred=test_pred_mitigated,
    )

    test_eval_mitigated = test_df.copy()
    test_eval_mitigated["proba"] = test_proba
    test_eval_mitigated["pred"] = test_pred_mitigated

    fairness_mitigated = fairness_table(
        test_eval_mitigated,
        label_col=TARGET_COLUMN,
        pred_col="pred",
        proba_col="proba",
    )
    mitigated_gaps = fairness_gaps(fairness_mitigated)

    # 4) Robustness and monitoring
    robustness_df = run_robustness_suite(clf, test_df=test_df, threshold=baseline_threshold, seed=cfg.seed)

    current_df = test_df.copy()
    current_df["years_exp"] = np.clip(current_df["years_exp"] * 1.15, 0.0, 30.0)
    current_df["test_score"] = np.clip(current_df["test_score"] * 0.95 + 1.0, 0.0, 100.0)
    monitoring_df = monitoring_snapshot(
        reference_df=train_df,
        current_df=current_df,
        ks_threshold=cfg.drift_ks_threshold,
        psi_threshold=cfg.drift_psi_threshold,
    )

    # 5) Governance outputs
    risk_summary = aia_summary(
        system_id="HA-20260222-a26b56",
        baseline_metrics=baseline_metrics,
        fairness_gaps=baseline_gaps,
    )
    release_gate = deployment_gate_check(
        baseline_metrics=mitigated_metrics,
        fairness_gaps=mitigated_gaps,
        monitoring_alert_count=int((monitoring_df["status"] == "alert").sum()),
    )
    incident_template = incident_ticket_template()

    summary_md = _build_pipeline_summary(
        cfg=cfg,
        dataset_overview=dataset_overview,
        baseline_metrics=baseline_metrics,
        mitigated_metrics=mitigated_metrics,
        baseline_gaps=baseline_gaps,
        mitigated_gaps=mitigated_gaps,
        baseline_threshold=baseline_threshold,
        mitigated_threshold=mitigated_threshold,
    )
    card_md = _build_model_card(
        baseline_metrics=baseline_metrics,
        mitigated_metrics=mitigated_metrics,
        baseline_gaps=baseline_gaps,
        mitigated_gaps=mitigated_gaps,
        baseline_threshold=baseline_threshold,
        mitigated_threshold=mitigated_threshold,
    )

    # 6) Persist artifacts
    write_json(out_dir / "dataset_overview.json", dataset_overview)
    write_json(out_dir / "metrics_baseline.json", baseline_metrics)
    write_json(out_dir / "metrics_mitigated.json", mitigated_metrics)
    write_json(out_dir / "fairness_gaps_baseline.json", baseline_gaps)
    write_json(out_dir / "fairness_gaps_mitigated.json", mitigated_gaps)
    write_json(out_dir / "aia_risk_assessment.json", risk_summary)
    write_json(out_dir / "release_gate_decision.json", release_gate)
    write_json(out_dir / "incident_ticket_template.json", incident_template)

    write_dataframe(out_dir / "fairness_table_baseline.csv", fairness_baseline)
    write_dataframe(out_dir / "fairness_table_mitigated.csv", fairness_mitigated)
    write_dataframe(out_dir / "threshold_search.csv", threshold_grid)
    write_dataframe(out_dir / "robustness_suite.csv", robustness_df)
    write_dataframe(out_dir / "monitoring_snapshot.csv", monitoring_df)

    write_markdown_summary(out_dir / "pipeline_summary.md", summary_md)
    write_markdown_summary(out_dir / "model_card_extended.md", card_md)

    joblib.dump(clf, out_dir / "model_baseline.joblib")

    return {
        "config": cfg,
        "dataset_overview": dataset_overview,
        "baseline_metrics": baseline_metrics,
        "mitigated_metrics": mitigated_metrics,
        "baseline_gaps": baseline_gaps,
        "mitigated_gaps": mitigated_gaps,
        "baseline_threshold": baseline_threshold,
        "mitigated_threshold": mitigated_threshold,
        "robustness": robustness_df,
        "monitoring": monitoring_df,
        "release_gate": release_gate,
        "output_dir": out_dir,
    }
