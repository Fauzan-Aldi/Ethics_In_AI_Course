#!/usr/bin/env python3
"""Generate reproducible artifacts for Topic 12 AI regulation and governance."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REQUIRED_FRAMEWORK_COLUMNS = [
    "regime_id",
    "jurisdiction",
    "instrument_name",
    "instrument_type",
    "binding_level",
    "risk_tier_model",
    "prohibited_practices",
    "high_risk_obligations",
    "transparency_obligations",
    "conformity_assessment_mode",
    "max_fine_amount",
    "max_fine_unit",
    "primary_enforcer",
    "effective_date",
    "source_url",
]

REQUIRED_ENFORCEMENT_COLUMNS = [
    "action_id",
    "jurisdiction",
    "authority",
    "year",
    "sector",
    "violation_category",
    "enforcement_type",
    "penalty_amount",
    "penalty_currency",
    "penalty_amount_usd_millions",
    "source_url",
]

REQUIRED_DOMAIN_COLUMNS = [
    "domain_id",
    "domain_name",
    "sector_group",
    "criticality_score",
    "regulatory_exposure_score",
    "false_positive_cost_score",
    "false_negative_cost_score",
    "oversight_intensity_score",
    "max_fpr_budget",
    "primary_failure_modes",
    "required_controls",
    "priority_kpis",
    "notes",
]

REQUIRED_CASE_COLUMNS = [
    "case_id",
    "domain_name",
    "jurisdiction",
    "use_case",
    "risk_level",
    "data_sensitivity",
    "automation_level",
    "primary_harm",
    "control_gap",
    "recommended_controls",
    "evidence_requirements",
    "gap_governance",
    "gap_assurance",
    "gap_transparency",
    "gap_monitoring",
]

FIGURE_FILES = [
    "fig_regime_bindingness.png",
    "fig_obligation_coverage_heatmap.png",
    "fig_penalty_ceiling_comparison.png",
    "fig_enforcement_actions_by_year.png",
    "fig_enforcement_actions_by_sector.png",
    "fig_certification_pathway_map.png",
    "fig_compliance_timeline.png",
    "fig_policy_gap_matrix.png",
]

TABLE_BASE_NAMES = [
    "tab_framework_comparison",
    "tab_enforcement_summary",
    "tab_certification_mapping",
    "tab_timeline",
    "tab_recommendations",
]

EXTENDED_FIGURE_FILES = [
    "fig_domain_risk_scorecard.png",
    "fig_domain_control_coverage_heatmap.png",
    "fig_case_study_gap_heatmap.png",
    "fig_neyman_pearson_thresholds.png",
    "fig_calibration_reliability.png",
    "fig_pac_bayes_bound_curve.png",
    "fig_domain_case_network.png",
    "fig_domain_residual_risk_waterfall.png",
]

EXTENDED_TABLE_BASE_NAMES = [
    "tab_domain_module_overview",
    "tab_case_study_matrix",
    "tab_math_proof_walkthrough",
    "tab_domain_control_checklist",
    "tab_threshold_policy_recommendations",
]

CONTROL_CATALOG = [
    "data_governance",
    "model_validation",
    "human_oversight",
    "incident_response",
    "transparency",
    "audit_logging",
    "fallback",
    "red_team",
    "drift_monitoring",
]

SOURCE_CUTOFF_DATE = "2026-02-25"


@dataclass
class PipelineArgs:
    framework_data: Path
    enforcement_data: Path
    fig_out: Path
    table_out: Path
    metrics_out: Path
    domain_data: Path
    case_data: Path
    extended_fig_out: Path
    extended_table_out: Path
    extended_metrics_out: Path
    seed: int


def parse_args() -> PipelineArgs:
    parser = argparse.ArgumentParser(description="Generate regulation/governance artifacts")
    parser.add_argument("--framework-data", required=True)
    parser.add_argument("--enforcement-data", required=True)
    parser.add_argument("--fig-out", required=True)
    parser.add_argument("--table-out", required=True)
    parser.add_argument("--metrics-out", required=True)
    parser.add_argument("--domain-data", default="code/data/domain_governance_profiles.csv")
    parser.add_argument("--case-data", default="code/data/case_studies_extended.csv")
    parser.add_argument("--extended-fig-out", default="code/outputs/figures/extended")
    parser.add_argument("--extended-table-out", default="code/outputs/tables/extended")
    parser.add_argument("--extended-metrics-out", default="code/outputs/metrics/extended_results_summary.json")
    parser.add_argument("--seed", type=int, default=42)
    ns = parser.parse_args()
    return PipelineArgs(
        framework_data=Path(ns.framework_data),
        enforcement_data=Path(ns.enforcement_data),
        fig_out=Path(ns.fig_out),
        table_out=Path(ns.table_out),
        metrics_out=Path(ns.metrics_out),
        domain_data=Path(ns.domain_data),
        case_data=Path(ns.case_data),
        extended_fig_out=Path(ns.extended_fig_out),
        extended_table_out=Path(ns.extended_table_out),
        extended_metrics_out=Path(ns.extended_metrics_out),
        seed=ns.seed,
    )


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def validate_columns(df: pd.DataFrame, required: Iterable[str], name: str) -> None:
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"{name} missing required columns: {missing}")


def validate_non_empty(df: pd.DataFrame, columns: Iterable[str], name: str) -> None:
    for col in columns:
        if df[col].isna().any() or (df[col].astype(str).str.strip() == "").any():
            raise ValueError(f"{name} contains missing/blank values in column '{col}'")


def split_semicolon_values(value: str) -> List[str]:
    parts = [item.strip().lower() for item in str(value).split(";")]
    return [item for item in parts if item]


def save_table(base_name: str, df: pd.DataFrame, table_out: Path) -> None:
    csv_path = table_out / f"{base_name}.csv"
    tex_path = table_out / f"{base_name}.tex"
    df.to_csv(csv_path, index=False)
    with tex_path.open("w", encoding="utf-8") as handle:
        handle.write(df.to_latex(index=False, escape=True))


def save_figure(path: Path) -> None:
    plt.tight_layout()
    plt.savefig(path, dpi=220)
    plt.close()


def normalize_frameworks(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    validate_non_empty(df, ["regime_id", "jurisdiction", "instrument_name", "binding_level", "source_url"], "framework data")
    df["effective_date"] = pd.to_datetime(df["effective_date"], format="%Y-%m-%d", errors="raise")
    df["max_fine_amount"] = pd.to_numeric(df["max_fine_amount"], errors="raise")
    df["binding_level"] = df["binding_level"].str.lower().str.strip()
    df["risk_tier_model"] = df["risk_tier_model"].astype(str).str.lower().str.strip()
    df["conformity_assessment_mode"] = df["conformity_assessment_mode"].fillna("").astype(str)
    df["binding_score"] = df["binding_level"].map({"voluntary": 0, "hybrid": 1, "binding": 2})
    if df["binding_score"].isna().any():
        raise ValueError("framework data contains unsupported binding_level values")

    for col in ["prohibited_practices", "high_risk_obligations", "transparency_obligations"]:
        df[col] = df[col].fillna("").astype(str)

    df["has_prohibited_practices"] = (df["prohibited_practices"].str.lower() != "none") & (
        df["prohibited_practices"].str.strip() != ""
    )
    df["has_high_risk_obligations"] = (df["high_risk_obligations"].str.lower() != "none") & (
        df["high_risk_obligations"].str.strip() != ""
    )
    df["has_transparency_obligations"] = (df["transparency_obligations"].str.lower() != "none") & (
        df["transparency_obligations"].str.strip() != ""
    )
    df["has_conformity_mode"] = (df["conformity_assessment_mode"].str.lower() != "none") & (
        df["conformity_assessment_mode"].str.strip() != ""
    )
    return df


def normalize_enforcement(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    validate_non_empty(df, ["action_id", "jurisdiction", "authority", "sector", "violation_category"], "enforcement data")
    df["year"] = pd.to_numeric(df["year"], errors="raise").astype(int)
    df["penalty_amount"] = pd.to_numeric(df["penalty_amount"], errors="raise")
    df["penalty_amount_usd_millions"] = pd.to_numeric(df["penalty_amount_usd_millions"], errors="raise")
    if (df["year"] < 2000).any() or (df["year"] > 2100).any():
        raise ValueError("enforcement data contains out-of-range year values")
    return df


def normalize_domain_profiles(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    validate_non_empty(df, ["domain_id", "domain_name", "required_controls", "priority_kpis"], "domain profile data")

    score_cols = [
        "criticality_score",
        "regulatory_exposure_score",
        "false_positive_cost_score",
        "false_negative_cost_score",
        "oversight_intensity_score",
    ]
    for col in score_cols:
        df[col] = pd.to_numeric(df[col], errors="raise")
        if ((df[col] < 1) | (df[col] > 5)).any():
            raise ValueError(f"domain profile column '{col}' must be between 1 and 5")

    df["max_fpr_budget"] = pd.to_numeric(df["max_fpr_budget"], errors="raise")
    if ((df["max_fpr_budget"] <= 0) | (df["max_fpr_budget"] >= 1)).any():
        raise ValueError("domain profile max_fpr_budget must be in (0, 1)")

    df["required_controls_list"] = df["required_controls"].apply(split_semicolon_values)
    unknown_controls: List[str] = []
    for controls in df["required_controls_list"]:
        for control in controls:
            if control not in CONTROL_CATALOG:
                unknown_controls.append(control)
    if unknown_controls:
        unique = sorted(set(unknown_controls))
        raise ValueError(f"domain profile contains unknown controls: {unique}")

    norm = df[[
        "criticality_score",
        "regulatory_exposure_score",
        "false_positive_cost_score",
        "false_negative_cost_score",
        "oversight_intensity_score",
    ]] / 5.0

    weighted_risk = (
        0.25 * norm["criticality_score"]
        + 0.25 * norm["regulatory_exposure_score"]
        + 0.15 * norm["false_positive_cost_score"]
        + 0.25 * norm["false_negative_cost_score"]
        + 0.10 * norm["oversight_intensity_score"]
    )

    df["weighted_risk_score"] = (weighted_risk * 100.0).round(2)
    df["control_count"] = df["required_controls_list"].apply(len)
    df["control_coverage_ratio"] = (df["control_count"] / float(len(CONTROL_CATALOG))).round(4)
    df["assurance_readiness_score"] = (
        100.0 * (0.55 * df["control_coverage_ratio"] + 0.45 * (df["oversight_intensity_score"] / 5.0))
    ).round(2)
    df["residual_risk_score"] = (df["weighted_risk_score"] * (1.0 - 0.40 * df["control_coverage_ratio"]))
    df["residual_risk_score"] = df["residual_risk_score"].round(2)
    return df


def normalize_case_studies(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    validate_non_empty(df, ["case_id", "domain_name", "jurisdiction", "use_case", "risk_level"], "case study data")

    gap_cols = ["gap_governance", "gap_assurance", "gap_transparency", "gap_monitoring"]
    for col in gap_cols:
        df[col] = pd.to_numeric(df[col], errors="raise").astype(int)
        if ((df[col] < 0) | (df[col] > 3)).any():
            raise ValueError(f"case study column '{col}' must be in [0, 3]")

    level_map = {"low": 1.0, "medium": 1.25, "high": 1.5, "critical": 1.8}
    df["risk_level"] = df["risk_level"].str.lower().str.strip()
    if (~df["risk_level"].isin(level_map)).any():
        bad = sorted(df.loc[~df["risk_level"].isin(level_map), "risk_level"].unique())
        raise ValueError(f"case study risk_level contains unsupported values: {bad}")

    df["risk_weight"] = df["risk_level"].map(level_map)
    df["gap_total"] = df[gap_cols].sum(axis=1)
    df["residual_gap_score"] = (df["gap_total"] * df["risk_weight"]).round(2)
    return df


# -------- Canonical Figures --------

def figure_regime_bindingness(framework_df: pd.DataFrame, fig_out: Path) -> None:
    ranked = framework_df.sort_values(["binding_score", "jurisdiction"], ascending=[False, True])
    plt.figure(figsize=(10, 4.8))
    colors = ["#1f77b4" if score == 2 else "#ff7f0e" if score == 1 else "#2ca02c" for score in ranked["binding_score"]]
    plt.bar(ranked["jurisdiction"], ranked["binding_score"], color=colors)
    plt.yticks([0, 1, 2], ["Voluntary", "Hybrid", "Binding"])
    plt.xticks(rotation=30, ha="right")
    plt.title("Bindingness Classification Across Frameworks")
    plt.ylabel("Bindingness Level")
    save_figure(fig_out / "fig_regime_bindingness.png")


def figure_obligation_heatmap(framework_df: pd.DataFrame, fig_out: Path) -> None:
    matrix = pd.DataFrame(
        {
            "ProhibitedPractices": framework_df["has_prohibited_practices"].astype(int).to_numpy(),
            "HighRiskObligations": framework_df["has_high_risk_obligations"].astype(int).to_numpy(),
            "TransparencyObligations": framework_df["has_transparency_obligations"].astype(int).to_numpy(),
            "RiskTierModel": framework_df["risk_tier_model"].isin(["yes", "partial"]).astype(int).to_numpy(),
        },
        index=framework_df["jurisdiction"].to_numpy(),
    )

    plt.figure(figsize=(9.2, 4.8))
    plt.imshow(matrix.values, aspect="auto", cmap="YlGn", vmin=0, vmax=1)
    plt.colorbar(label="Coverage (0/1)")
    plt.xticks(np.arange(matrix.shape[1]), matrix.columns, rotation=30, ha="right")
    plt.yticks(np.arange(matrix.shape[0]), matrix.index)
    plt.title("Obligation Coverage Heatmap")
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            plt.text(j, i, str(matrix.values[i, j]), ha="center", va="center", color="black", fontsize=8)
    save_figure(fig_out / "fig_obligation_coverage_heatmap.png")


def figure_penalty_ceiling(framework_df: pd.DataFrame, fig_out: Path) -> None:
    ranked = framework_df.sort_values("max_fine_amount", ascending=False)
    plt.figure(figsize=(10, 4.8))
    plt.bar(ranked["jurisdiction"], ranked["max_fine_amount"], color="#9467bd")
    plt.xticks(rotation=30, ha="right")
    plt.ylabel("Max Fine Amount (Nominal)")
    plt.title("Reported Penalty Ceiling Comparison")
    save_figure(fig_out / "fig_penalty_ceiling_comparison.png")


def figure_enforcement_by_year(enforcement_df: pd.DataFrame, fig_out: Path) -> None:
    by_year = enforcement_df.groupby("year", as_index=False)["action_id"].count().rename(columns={"action_id": "action_count"})
    plt.figure(figsize=(8, 4.4))
    plt.plot(by_year["year"], by_year["action_count"], marker="o", linewidth=2, color="#d62728")
    plt.xticks(by_year["year"])
    plt.ylabel("Action Count")
    plt.xlabel("Year")
    plt.title("Sample Enforcement Actions by Year")
    save_figure(fig_out / "fig_enforcement_actions_by_year.png")


def figure_enforcement_by_sector(enforcement_df: pd.DataFrame, fig_out: Path) -> None:
    by_sector = enforcement_df.groupby("sector", as_index=False)["action_id"].count().rename(columns={"action_id": "action_count"})
    by_sector = by_sector.sort_values("action_count", ascending=False)
    plt.figure(figsize=(10.5, 5.0))
    plt.barh(by_sector["sector"], by_sector["action_count"], color="#8c564b")
    plt.xlabel("Action Count")
    plt.title("Sample Enforcement Actions by Sector")
    plt.gca().invert_yaxis()
    save_figure(fig_out / "fig_enforcement_actions_by_sector.png")


def figure_certification_pathway(framework_df: pd.DataFrame, fig_out: Path) -> None:
    plt.figure(figsize=(11.5, 4.8))
    plt.axis("off")

    ordered = framework_df.sort_values("binding_score", ascending=False).reset_index(drop=True)
    x_positions = np.linspace(0.08, 0.92, len(ordered))
    y = 0.55

    for idx, row in ordered.iterrows():
        x = x_positions[idx]
        mode = str(row["conformity_assessment_mode"])
        short_mode = mode if len(mode) <= 36 else mode[:33] + "..."
        label = f"{row['jurisdiction']}\\n{row['binding_level'].title()}\\n{short_mode}"
        plt.text(
            x,
            y,
            label,
            ha="center",
            va="center",
            fontsize=8,
            bbox={"boxstyle": "round,pad=0.4", "facecolor": "#f2f2f2", "edgecolor": "#555555"},
            transform=plt.gca().transAxes,
        )
        if idx < len(ordered) - 1:
            next_x = x_positions[idx + 1]
            plt.annotate(
                "",
                xy=(next_x - 0.04, y),
                xytext=(x + 0.04, y),
                arrowprops={"arrowstyle": "->", "lw": 1.2, "color": "#444444"},
                xycoords=plt.gca().transAxes,
            )

    plt.title("Certification and Compliance Pathway Snapshot")
    save_figure(fig_out / "fig_certification_pathway_map.png")


def figure_timeline(framework_df: pd.DataFrame, fig_out: Path) -> None:
    timeline = framework_df.sort_values("effective_date")
    x = timeline["effective_date"]
    y = np.arange(len(timeline))

    plt.figure(figsize=(10.5, 4.8))
    plt.hlines(y=y, xmin=x.min(), xmax=x.max(), color="#bbbbbb", linewidth=1)
    plt.scatter(x, y, color="#17becf", s=65)
    plt.yticks(y, timeline["jurisdiction"])
    plt.xlabel("Effective Date")
    plt.title("Compliance Timeline Across Frameworks")
    save_figure(fig_out / "fig_compliance_timeline.png")


def figure_policy_gap(framework_df: pd.DataFrame, fig_out: Path) -> None:
    gap = pd.DataFrame(index=framework_df["jurisdiction"].to_numpy())
    gap["EnforceabilityGap"] = (2 - framework_df["binding_score"]).to_numpy()
    gap["CertificationGap"] = (1 - framework_df["has_conformity_mode"].astype(int)).to_numpy()
    gap["TransparencyGap"] = (1 - framework_df["has_transparency_obligations"].astype(int)).to_numpy()
    gap = gap.fillna(0).astype(int)

    plt.figure(figsize=(9.2, 4.8))
    plt.imshow(gap.values, aspect="auto", cmap="OrRd", vmin=0, vmax=2)
    plt.colorbar(label="Gap Score (0 low, 2 high)")
    plt.xticks(np.arange(gap.shape[1]), gap.columns, rotation=30, ha="right")
    plt.yticks(np.arange(gap.shape[0]), gap.index)
    plt.title("Policy Gap Matrix")
    for i in range(gap.shape[0]):
        for j in range(gap.shape[1]):
            plt.text(j, i, str(int(gap.values[i, j])), ha="center", va="center", color="black", fontsize=8)
    save_figure(fig_out / "fig_policy_gap_matrix.png")


def build_tables(framework_df: pd.DataFrame, enforcement_df: pd.DataFrame, table_out: Path) -> None:
    framework_table = framework_df[
        [
            "jurisdiction",
            "instrument_name",
            "binding_level",
            "risk_tier_model",
            "max_fine_unit",
            "effective_date",
        ]
    ].copy()
    framework_table["effective_date"] = framework_table["effective_date"].dt.strftime("%Y-%m-%d")
    save_table("tab_framework_comparison", framework_table, table_out)

    enforcement_table = (
        enforcement_df.groupby(["jurisdiction", "authority"], as_index=False)
        .agg(
            action_count=("action_id", "count"),
            total_penalty_usd_millions=("penalty_amount_usd_millions", "sum"),
            latest_year=("year", "max"),
        )
        .sort_values(["action_count", "total_penalty_usd_millions"], ascending=[False, False])
    )
    save_table("tab_enforcement_summary", enforcement_table, table_out)

    certification_table = framework_df[["jurisdiction", "instrument_name", "conformity_assessment_mode", "primary_enforcer"]].copy()
    certification_table["conformity_assessment_mode"] = certification_table["conformity_assessment_mode"].apply(
        lambda text: text if len(str(text)) <= 54 else str(text)[:51] + "..."
    )
    save_table("tab_certification_mapping", certification_table, table_out)

    timeline_table = framework_df[["jurisdiction", "instrument_name", "effective_date", "binding_level"]].copy()
    timeline_table = timeline_table.sort_values("effective_date")
    timeline_table["effective_date"] = timeline_table["effective_date"].dt.strftime("%Y-%m-%d")
    save_table("tab_timeline", timeline_table, table_out)

    recommendations = pd.DataFrame(
        [
            {
                "recommendation_id": "R1",
                "recommendation": "Adopt risk-tiered requirements with explicit prohibited practice lists",
                "priority": "High",
                "rationale": "Reduces ambiguity in deployment boundaries",
            },
            {
                "recommendation_id": "R2",
                "recommendation": "Require auditable conformity assessment for high-impact systems",
                "priority": "High",
                "rationale": "Improves verifiability and cross-border trust",
            },
            {
                "recommendation_id": "R3",
                "recommendation": "Standardize transparency notices and model provenance metadata",
                "priority": "Medium",
                "rationale": "Supports downstream accountability and incident response",
            },
            {
                "recommendation_id": "R4",
                "recommendation": "Publish annual enforcement dashboards with sector-level detail",
                "priority": "Medium",
                "rationale": "Improves policy feedback loops and deterrence",
            },
            {
                "recommendation_id": "R5",
                "recommendation": "Align certification terminology with ISO-based governance standards",
                "priority": "Medium",
                "rationale": "Reduces interoperability friction across jurisdictions",
            },
        ]
    )
    save_table("tab_recommendations", recommendations, table_out)


# -------- Extended Analytics --------

def build_domain_control_matrix(domain_df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, row in domain_df.iterrows():
        controls = set(row["required_controls_list"])
        rows.append({control: int(control in controls) for control in CONTROL_CATALOG})
    matrix = pd.DataFrame(rows, index=domain_df["domain_name"].to_list())
    return matrix


def mean_to_beta_params(mean: float, concentration: float = 18.0) -> Tuple[float, float]:
    mean = float(np.clip(mean, 0.02, 0.98))
    concentration = float(max(concentration, 2.0))
    alpha = mean * concentration
    beta = (1.0 - mean) * concentration
    return alpha, beta


def simulate_domain_scores(row: pd.Series, rng: np.random.Generator, n: int = 1800) -> Tuple[np.ndarray, np.ndarray]:
    difficulty = float(row["residual_risk_score"] / 100.0)

    pos_mean = float(np.clip(0.87 - 0.30 * difficulty, 0.55, 0.92))
    neg_mean = float(np.clip(0.16 + 0.30 * difficulty, 0.06, 0.44))

    conc = float(np.clip(25.0 - 8.0 * difficulty, 8.0, 25.0))
    pos_a, pos_b = mean_to_beta_params(pos_mean, conc)
    neg_a, neg_b = mean_to_beta_params(neg_mean, conc)

    pos_scores = rng.beta(pos_a, pos_b, size=n)
    neg_scores = rng.beta(neg_a, neg_b, size=n)
    return pos_scores, neg_scores


def build_threshold_curves(domain_df: pd.DataFrame, seed: int) -> Tuple[Dict[str, pd.DataFrame], pd.DataFrame]:
    thresholds = np.linspace(0.01, 0.99, 99)
    curves: Dict[str, pd.DataFrame] = {}
    summary_rows: List[Dict[str, float]] = []

    for idx, (_, row) in enumerate(domain_df.iterrows()):
        rng = np.random.default_rng(seed + 71 * (idx + 1))
        pos_scores, neg_scores = simulate_domain_scores(row, rng)

        fprs = np.array([(neg_scores >= thr).mean() for thr in thresholds])
        tprs = np.array([(pos_scores >= thr).mean() for thr in thresholds])
        curve = pd.DataFrame({"threshold": thresholds, "fpr": fprs, "tpr": tprs})
        curves[row["domain_name"]] = curve

        alpha = float(row["max_fpr_budget"])
        feasible = curve[curve["fpr"] <= alpha]
        if feasible.empty:
            selected = curve.sort_values(["fpr", "tpr"], ascending=[True, False]).iloc[0]
        else:
            selected = feasible.sort_values(["tpr", "threshold"], ascending=[False, True]).iloc[0]

        summary_rows.append(
            {
                "domain_name": row["domain_name"],
                "alpha_budget": alpha,
                "threshold_star": float(selected["threshold"]),
                "fpr_at_threshold": float(selected["fpr"]),
                "tpr_at_threshold": float(selected["tpr"]),
            }
        )

    summary = pd.DataFrame(summary_rows)
    return curves, summary


def build_calibration_profiles(domain_df: pd.DataFrame, seed: int) -> Tuple[Dict[str, pd.DataFrame], pd.DataFrame]:
    profile_map: Dict[str, pd.DataFrame] = {}
    summary_rows: List[Dict[str, float]] = []

    bins = np.linspace(0.0, 1.0, 11)
    labels = np.arange(10)

    for idx, (_, row) in enumerate(domain_df.iterrows()):
        rng = np.random.default_rng(seed + 157 * (idx + 1))
        pos_scores, neg_scores = simulate_domain_scores(row, rng, n=2400)

        scores = np.concatenate([pos_scores, neg_scores])
        y = np.concatenate([np.ones_like(pos_scores), np.zeros_like(neg_scores)])

        noise = rng.normal(loc=0.0, scale=0.04 + 0.05 * row["residual_risk_score"] / 100.0, size=scores.shape[0])
        calibrated_scores = np.clip(scores + noise, 0.0, 1.0)

        bucket = pd.cut(calibrated_scores, bins=bins, labels=labels, include_lowest=True)
        tmp = pd.DataFrame({"score": calibrated_scores, "y": y, "bucket": bucket}).dropna()

        grouped = (
            tmp.groupby("bucket", observed=False)
            .agg(pred_mean=("score", "mean"), true_rate=("y", "mean"), count=("y", "size"))
            .reset_index(drop=True)
        )
        grouped["abs_gap"] = (grouped["pred_mean"] - grouped["true_rate"]).abs()
        grouped["weight"] = grouped["count"] / float(grouped["count"].sum())
        ace = float((grouped["abs_gap"] * grouped["weight"]).sum())

        profile_map[row["domain_name"]] = grouped
        summary_rows.append({"domain_name": row["domain_name"], "absolute_calibration_error": ace})

    summary = pd.DataFrame(summary_rows)
    return profile_map, summary


def compute_pac_bayes_bound(empirical_risk: np.ndarray, kl: np.ndarray, n: int, delta: float) -> np.ndarray:
    # Simple PAC-Bayes style upper bound surrogate for reproducible comparison.
    penalty = np.sqrt(np.maximum(kl + np.log((2.0 * np.sqrt(n)) / delta), 0.0) / (2.0 * n))
    return np.clip(empirical_risk + penalty, 0.0, 1.0)


def figure_domain_risk_scorecard(domain_df: pd.DataFrame, fig_out: Path) -> None:
    ranked = domain_df.sort_values("residual_risk_score", ascending=False)
    plt.figure(figsize=(11.0, 5.2))
    plt.bar(ranked["domain_name"], ranked["weighted_risk_score"], color="#4c78a8", label="Weighted Risk")
    plt.bar(ranked["domain_name"], ranked["residual_risk_score"], color="#f58518", alpha=0.8, label="Residual Risk")
    plt.xticks(rotation=30, ha="right")
    plt.ylabel("Score (0-100)")
    plt.title("Domain Risk Scorecard")
    plt.legend()
    save_figure(fig_out / "fig_domain_risk_scorecard.png")


def figure_domain_control_heatmap(control_matrix: pd.DataFrame, fig_out: Path) -> None:
    plt.figure(figsize=(11.4, 5.4))
    plt.imshow(control_matrix.values, aspect="auto", cmap="Blues", vmin=0, vmax=1)
    plt.colorbar(label="Control Present (0/1)")
    plt.xticks(np.arange(control_matrix.shape[1]), control_matrix.columns, rotation=30, ha="right")
    plt.yticks(np.arange(control_matrix.shape[0]), control_matrix.index)
    plt.title("Domain Control Coverage Heatmap")
    for i in range(control_matrix.shape[0]):
        for j in range(control_matrix.shape[1]):
            plt.text(j, i, str(int(control_matrix.iloc[i, j])), ha="center", va="center", color="black", fontsize=7)
    save_figure(fig_out / "fig_domain_control_coverage_heatmap.png")


def figure_case_gap_heatmap(case_df: pd.DataFrame, fig_out: Path) -> None:
    ordered = case_df.sort_values(["risk_level", "residual_gap_score"], ascending=[False, False]).copy()
    mat = ordered[["gap_governance", "gap_assurance", "gap_transparency", "gap_monitoring"]]

    plt.figure(figsize=(11.0, 6.0))
    plt.imshow(mat.values, aspect="auto", cmap="Reds", vmin=0, vmax=3)
    plt.colorbar(label="Gap Severity (0-3)")
    plt.xticks(np.arange(mat.shape[1]), ["Governance", "Assurance", "Transparency", "Monitoring"], rotation=20, ha="right")
    plt.yticks(np.arange(mat.shape[0]), ordered["case_id"])
    plt.title("Case Study Gap Heatmap")
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            plt.text(j, i, str(int(mat.iloc[i, j])), ha="center", va="center", color="black", fontsize=7)
    save_figure(fig_out / "fig_case_study_gap_heatmap.png")


def figure_neyman_pearson(curves: Dict[str, pd.DataFrame], threshold_summary: pd.DataFrame, fig_out: Path) -> None:
    plt.figure(figsize=(10.0, 5.6))
    for domain, curve in curves.items():
        plt.plot(curve["fpr"], curve["tpr"], linewidth=1.7, label=domain)

    for _, row in threshold_summary.iterrows():
        plt.scatter(row["fpr_at_threshold"], row["tpr_at_threshold"], s=30, color="black")

    plt.plot([0, 1], [0, 1], linestyle="--", color="#777777", linewidth=1)
    plt.xlim(0, 1)
    plt.ylim(0, 1)
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("Neyman-Pearson Threshold Curves by Domain")
    plt.legend(fontsize=7, ncol=2, loc="lower right")
    save_figure(fig_out / "fig_neyman_pearson_thresholds.png")


def figure_calibration_reliability(calibration_profiles: Dict[str, pd.DataFrame], fig_out: Path) -> None:
    selected_domains = list(calibration_profiles.keys())[:4]
    fig, axes = plt.subplots(2, 2, figsize=(10.5, 8.0))

    for ax, domain in zip(axes.flat, selected_domains):
        profile = calibration_profiles[domain]
        ax.plot(profile["pred_mean"], profile["true_rate"], marker="o", linewidth=1.8)
        ax.plot([0, 1], [0, 1], linestyle="--", color="#777777", linewidth=1)
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.set_title(domain)
        ax.set_xlabel("Predicted probability")
        ax.set_ylabel("Empirical frequency")

    for ax in axes.flat[len(selected_domains):]:
        ax.axis("off")

    fig.suptitle("Calibration Reliability Profiles (Representative Domains)")
    save_figure(fig_out / "fig_calibration_reliability.png")


def figure_pac_bayes_curve(domain_df: pd.DataFrame, fig_out: Path, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed + 404)
    complexities = np.linspace(0.05, 1.8, 12)

    rows = []
    plt.figure(figsize=(10.2, 5.4))
    for idx, row in domain_df.iterrows():
        empirical = np.clip(0.08 + 0.003 * row["residual_risk_score"] + rng.normal(0.0, 0.005, size=len(complexities)), 0.03, 0.45)
        kl = complexities * (1.0 + 0.1 * idx)
        bound = compute_pac_bayes_bound(empirical, kl, n=1200, delta=0.05)

        plt.plot(complexities, bound, linewidth=1.6, label=row["domain_name"])

        rows.append(
            pd.DataFrame(
                {
                    "domain_name": row["domain_name"],
                    "complexity": complexities,
                    "empirical_risk": empirical,
                    "pac_bayes_bound": bound,
                }
            )
        )

    plt.xlabel("Model complexity proxy (KL scale)")
    plt.ylabel("Upper bound on expected risk")
    plt.title("PAC-Bayes Risk Bound Curves by Domain")
    plt.ylim(0, 1)
    plt.legend(fontsize=7, ncol=2)
    save_figure(fig_out / "fig_pac_bayes_bound_curve.png")

    return pd.concat(rows, ignore_index=True)


def figure_domain_case_network(case_df: pd.DataFrame, fig_out: Path) -> None:
    domains = sorted(case_df["domain_name"].unique())
    cases = case_df["case_id"].to_list()

    domain_y = {name: y for y, name in enumerate(np.linspace(0.92, 0.08, len(domains)))}
    case_y = {name: y for y, name in enumerate(np.linspace(0.94, 0.06, len(cases)))}

    fig, ax = plt.subplots(figsize=(12.0, 7.0))
    ax.axis("off")

    risk_color = {"low": "#4daf4a", "medium": "#377eb8", "high": "#ff7f00", "critical": "#e41a1c"}

    for domain in domains:
        y = domain_y[domain]
        ax.text(0.08, y, domain, fontsize=8, va="center", ha="left", bbox={"facecolor": "#e8f1fb", "edgecolor": "#4c78a8", "pad": 2})

    for case in cases:
        y = case_y[case]
        ax.text(0.93, y, case, fontsize=7, va="center", ha="right", bbox={"facecolor": "#f5f5f5", "edgecolor": "#888888", "pad": 2})

    for _, row in case_df.iterrows():
        y1 = domain_y[row["domain_name"]]
        y2 = case_y[row["case_id"]]
        color = risk_color.get(row["risk_level"], "#999999")
        ax.plot([0.24, 0.86], [y1, y2], color=color, linewidth=1.4, alpha=0.75)

    ax.set_title("Domain-to-Case Study Linkage Map", fontsize=12)
    save_figure(fig_out / "fig_domain_case_network.png")


def figure_residual_risk_waterfall(domain_df: pd.DataFrame, fig_out: Path) -> None:
    row = domain_df.sort_values("residual_risk_score", ascending=False).iloc[0]
    norm = {
        "criticality": row["criticality_score"] / 5.0,
        "regulatory": row["regulatory_exposure_score"] / 5.0,
        "fp_cost": row["false_positive_cost_score"] / 5.0,
        "fn_cost": row["false_negative_cost_score"] / 5.0,
        "oversight": row["oversight_intensity_score"] / 5.0,
        "coverage": row["control_coverage_ratio"],
    }

    labels = [
        "Base",
        "+ Criticality",
        "+ Regulatory",
        "+ FP Cost",
        "+ FN Cost",
        "- Oversight",
        "- Control Coverage",
    ]
    deltas = [
        25.0,
        18.0 * norm["criticality"],
        16.0 * norm["regulatory"],
        8.0 * norm["fp_cost"],
        14.0 * norm["fn_cost"],
        -12.0 * norm["oversight"],
        -18.0 * norm["coverage"],
    ]

    cumulative = [deltas[0]]
    for delta in deltas[1:]:
        cumulative.append(cumulative[-1] + delta)

    starts = [0.0]
    for i in range(1, len(deltas)):
        starts.append(cumulative[i - 1])

    colors = ["#4c78a8"] + ["#f58518" if d > 0 else "#54a24b" for d in deltas[1:]]

    plt.figure(figsize=(10.6, 5.0))
    for i, (start, delta, color) in enumerate(zip(starts, deltas, colors)):
        plt.bar(i, delta, bottom=start, color=color)

    plt.xticks(np.arange(len(labels)), labels, rotation=25, ha="right")
    plt.ylabel("Risk score contribution")
    plt.title(f"Residual Risk Waterfall ({row['domain_name']})")
    save_figure(fig_out / "fig_domain_residual_risk_waterfall.png")


def build_extended_tables(
    domain_df: pd.DataFrame,
    case_df: pd.DataFrame,
    control_matrix: pd.DataFrame,
    threshold_summary: pd.DataFrame,
    calibration_summary: pd.DataFrame,
    pac_bayes_df: pd.DataFrame,
    table_out: Path,
) -> None:
    domain_overview = domain_df[
        [
            "domain_name",
            "criticality_score",
            "regulatory_exposure_score",
            "weighted_risk_score",
            "assurance_readiness_score",
            "residual_risk_score",
            "max_fpr_budget",
            "priority_kpis",
        ]
    ].merge(threshold_summary, on="domain_name", how="left")
    domain_overview = domain_overview.merge(calibration_summary, on="domain_name", how="left")
    domain_overview = domain_overview.sort_values("residual_risk_score", ascending=False)
    save_table("tab_domain_module_overview", domain_overview, table_out)

    case_matrix = case_df[
        [
            "case_id",
            "domain_name",
            "jurisdiction",
            "risk_level",
            "use_case",
            "gap_governance",
            "gap_assurance",
            "gap_transparency",
            "gap_monitoring",
            "residual_gap_score",
            "recommended_controls",
        ]
    ].sort_values("residual_gap_score", ascending=False)
    save_table("tab_case_study_matrix", case_matrix, table_out)

    math_table = pd.DataFrame(
        [
            {
                "proposition_id": "P1",
                "statement": "Weighted governance score bounded in [0,1] with nonnegative weights summing to 1",
                "governance_implication": "Metric remains interpretable across frameworks and domains",
                "pipeline_link": "fig_domain_risk_scorecard and tab_domain_module_overview",
            },
            {
                "proposition_id": "P2",
                "statement": "Control improvements monotonically reduce residual risk proxy",
                "governance_implication": "Control investment has predictable directionality",
                "pipeline_link": "fig_domain_control_coverage_heatmap",
            },
            {
                "proposition_id": "P3",
                "statement": "Penalty concentration index is bounded and comparable across snapshots",
                "governance_implication": "Avoids over-reading aggregate penalties without concentration context",
                "pipeline_link": "tab_enforcement_summary",
            },
            {
                "proposition_id": "P4",
                "statement": "Threshold optimum exists over compact interval under bounded expected governance cost",
                "governance_implication": "Threshold governance should be policy-explicit and reproducible",
                "pipeline_link": "fig_neyman_pearson_thresholds and tab_threshold_policy_recommendations",
            },
            {
                "proposition_id": "P5",
                "statement": "PAC-Bayes KL bound penalizes posterior complexity",
                "governance_implication": "Assurance claims should include complexity-sensitive justification",
                "pipeline_link": "fig_pac_bayes_bound_curve",
            },
            {
                "proposition_id": "P6",
                "statement": "Calibration error bounds thresholded expectation deviation",
                "governance_implication": "Calibration quality is a release criterion not cosmetic metric",
                "pipeline_link": "fig_calibration_reliability",
            },
            {
                "proposition_id": "P7",
                "statement": "Neyman-Pearson thresholding maximizes power under fixed alpha budget",
                "governance_implication": "Institutional error budgets can be encoded directly in deployment rules",
                "pipeline_link": "tab_threshold_policy_recommendations",
            },
        ]
    )
    save_table("tab_math_proof_walkthrough", math_table, table_out)

    checklist = control_matrix.reset_index().rename(columns={"index": "domain_name"})
    checklist = checklist.merge(
        domain_df[["domain_name", "priority_kpis", "notes"]], on="domain_name", how="left"
    )
    save_table("tab_domain_control_checklist", checklist, table_out)

    recommendations = threshold_summary.copy()
    recommendations["policy_note"] = np.where(
        recommendations["fpr_at_threshold"] <= recommendations["alpha_budget"],
        "Threshold respects alpha budget",
        "Threshold exceeds alpha budget; tighten model or controls",
    )
    recommendations = recommendations.sort_values("alpha_budget")
    save_table("tab_threshold_policy_recommendations", recommendations, table_out)


# -------- Metrics --------

def build_metrics(
    framework_df: pd.DataFrame,
    enforcement_df: pd.DataFrame,
    domain_df: pd.DataFrame,
    case_df: pd.DataFrame,
    args: PipelineArgs,
) -> Dict[str, object]:
    key_metrics = {
        "framework_count": int(framework_df.shape[0]),
        "binding_framework_count": int((framework_df["binding_score"] == 2).sum()),
        "voluntary_framework_count": int((framework_df["binding_score"] == 0).sum()),
        "frameworks_with_risk_tier_model": int(framework_df["risk_tier_model"].isin(["yes", "partial"]).sum()),
        "enforcement_action_count": int(enforcement_df.shape[0]),
        "enforcement_total_penalty_usd_millions": float(enforcement_df["penalty_amount_usd_millions"].sum()),
        "max_observed_penalty_usd_millions": float(enforcement_df["penalty_amount_usd_millions"].max()),
        "domain_count": int(domain_df.shape[0]),
        "case_study_count": int(case_df.shape[0]),
        "avg_domain_residual_risk_score": float(domain_df["residual_risk_score"].mean()),
        "avg_case_residual_gap_score": float(case_df["residual_gap_score"].mean()),
    }

    payload = {
        "run_date_utc": datetime.now(timezone.utc).isoformat(),
        "seed": args.seed,
        "input_row_counts": {
            "regulatory_frameworks_master": int(framework_df.shape[0]),
            "enforcement_actions_sample": int(enforcement_df.shape[0]),
            "domain_governance_profiles": int(domain_df.shape[0]),
            "case_studies_extended": int(case_df.shape[0]),
        },
        "generated_figures": FIGURE_FILES,
        "generated_tables": TABLE_BASE_NAMES,
        "key_metrics": key_metrics,
        "extended_artifacts": {
            "figures_dir": str(args.extended_fig_out),
            "tables_dir": str(args.extended_table_out),
            "metrics_file": str(args.extended_metrics_out),
            "generated_figures": EXTENDED_FIGURE_FILES,
            "generated_tables": EXTENDED_TABLE_BASE_NAMES,
        },
        "source_cutoff_date": SOURCE_CUTOFF_DATE,
    }
    return payload


def build_extended_metrics(
    domain_df: pd.DataFrame,
    case_df: pd.DataFrame,
    threshold_summary: pd.DataFrame,
    calibration_summary: pd.DataFrame,
    pac_bayes_df: pd.DataFrame,
    args: PipelineArgs,
) -> Dict[str, object]:
    by_domain_case = case_df.groupby("domain_name", as_index=False).agg(
        case_count=("case_id", "count"),
        avg_case_gap_score=("residual_gap_score", "mean"),
    )

    domain_scores = domain_df[["domain_name", "weighted_risk_score", "residual_risk_score", "assurance_readiness_score"]].copy()
    domain_scores = domain_scores.merge(by_domain_case, on="domain_name", how="left")
    domain_scores = domain_scores.merge(threshold_summary, on="domain_name", how="left")
    domain_scores = domain_scores.merge(calibration_summary, on="domain_name", how="left")

    pac_summary = (
        pac_bayes_df.groupby("domain_name", as_index=False)
        .agg(
            pac_bayes_bound_min=("pac_bayes_bound", "min"),
            pac_bayes_bound_max=("pac_bayes_bound", "max"),
            pac_bayes_bound_mean=("pac_bayes_bound", "mean"),
        )
        .sort_values("pac_bayes_bound_mean", ascending=False)
    )

    output = {
        "run_date_utc": datetime.now(timezone.utc).isoformat(),
        "seed": args.seed,
        "input_row_counts": {
            "domain_governance_profiles": int(domain_df.shape[0]),
            "case_studies_extended": int(case_df.shape[0]),
        },
        "generated_figures": EXTENDED_FIGURE_FILES,
        "generated_tables": EXTENDED_TABLE_BASE_NAMES,
        "key_metrics": {
            "max_domain_residual_risk_score": float(domain_df["residual_risk_score"].max()),
            "min_domain_residual_risk_score": float(domain_df["residual_risk_score"].min()),
            "mean_absolute_calibration_error": float(calibration_summary["absolute_calibration_error"].mean()),
            "mean_threshold_star": float(threshold_summary["threshold_star"].mean()),
            "mean_tpr_at_threshold": float(threshold_summary["tpr_at_threshold"].mean()),
            "mean_fpr_at_threshold": float(threshold_summary["fpr_at_threshold"].mean()),
            "max_case_residual_gap_score": float(case_df["residual_gap_score"].max()),
        },
        "domain_metrics": domain_scores.to_dict(orient="records"),
        "math_metrics": {
            "pac_bayes_domain_summary": pac_summary.to_dict(orient="records"),
            "threshold_policy_summary": threshold_summary.to_dict(orient="records"),
            "calibration_summary": calibration_summary.to_dict(orient="records"),
        },
        "source_cutoff_date": SOURCE_CUTOFF_DATE,
    }
    return output


def generate_canonical_artifacts(framework_df: pd.DataFrame, enforcement_df: pd.DataFrame, args: PipelineArgs) -> None:
    ensure_dir(args.fig_out)
    ensure_dir(args.table_out)

    figure_regime_bindingness(framework_df, args.fig_out)
    figure_obligation_heatmap(framework_df, args.fig_out)
    figure_penalty_ceiling(framework_df, args.fig_out)
    figure_enforcement_by_year(enforcement_df, args.fig_out)
    figure_enforcement_by_sector(enforcement_df, args.fig_out)
    figure_certification_pathway(framework_df, args.fig_out)
    figure_timeline(framework_df, args.fig_out)
    figure_policy_gap(framework_df, args.fig_out)

    build_tables(framework_df, enforcement_df, args.table_out)


def generate_extended_artifacts(domain_df: pd.DataFrame, case_df: pd.DataFrame, args: PipelineArgs) -> Dict[str, pd.DataFrame]:
    ensure_dir(args.extended_fig_out)
    ensure_dir(args.extended_table_out)
    ensure_dir(args.extended_metrics_out.parent)

    control_matrix = build_domain_control_matrix(domain_df)
    curves, threshold_summary = build_threshold_curves(domain_df, seed=args.seed)
    calibration_profiles, calibration_summary = build_calibration_profiles(domain_df, seed=args.seed)

    figure_domain_risk_scorecard(domain_df, args.extended_fig_out)
    figure_domain_control_heatmap(control_matrix, args.extended_fig_out)
    figure_case_gap_heatmap(case_df, args.extended_fig_out)
    figure_neyman_pearson(curves, threshold_summary, args.extended_fig_out)
    figure_calibration_reliability(calibration_profiles, args.extended_fig_out)
    pac_bayes_df = figure_pac_bayes_curve(domain_df, args.extended_fig_out, seed=args.seed)
    figure_domain_case_network(case_df, args.extended_fig_out)
    figure_residual_risk_waterfall(domain_df, args.extended_fig_out)

    build_extended_tables(
        domain_df=domain_df,
        case_df=case_df,
        control_matrix=control_matrix,
        threshold_summary=threshold_summary,
        calibration_summary=calibration_summary,
        pac_bayes_df=pac_bayes_df,
        table_out=args.extended_table_out,
    )

    return {
        "threshold_summary": threshold_summary,
        "calibration_summary": calibration_summary,
        "pac_bayes": pac_bayes_df,
    }


def run(args: PipelineArgs) -> None:
    np.random.seed(args.seed)

    ensure_dir(args.metrics_out.parent)

    for required_path in [args.framework_data, args.enforcement_data, args.domain_data, args.case_data]:
        if not required_path.exists():
            raise FileNotFoundError(f"Required input file not found: {required_path}")

    framework_df = pd.read_csv(args.framework_data)
    enforcement_df = pd.read_csv(args.enforcement_data)
    domain_df = pd.read_csv(args.domain_data)
    case_df = pd.read_csv(args.case_data)

    validate_columns(framework_df, REQUIRED_FRAMEWORK_COLUMNS, "regulatory_frameworks_master.csv")
    validate_columns(enforcement_df, REQUIRED_ENFORCEMENT_COLUMNS, "enforcement_actions_sample.csv")
    validate_columns(domain_df, REQUIRED_DOMAIN_COLUMNS, "domain_governance_profiles.csv")
    validate_columns(case_df, REQUIRED_CASE_COLUMNS, "case_studies_extended.csv")

    framework_df = normalize_frameworks(framework_df)
    enforcement_df = normalize_enforcement(enforcement_df)
    domain_df = normalize_domain_profiles(domain_df)
    case_df = normalize_case_studies(case_df)

    missing_domains = sorted(set(case_df["domain_name"]) - set(domain_df["domain_name"]))
    if missing_domains:
        raise ValueError(f"case studies reference unknown domains: {missing_domains}")

    generate_canonical_artifacts(framework_df, enforcement_df, args)
    extended = generate_extended_artifacts(domain_df, case_df, args)

    metrics = build_metrics(framework_df, enforcement_df, domain_df, case_df, args)
    with args.metrics_out.open("w", encoding="utf-8") as handle:
        json.dump(metrics, handle, indent=2)

    extended_metrics = build_extended_metrics(
        domain_df=domain_df,
        case_df=case_df,
        threshold_summary=extended["threshold_summary"],
        calibration_summary=extended["calibration_summary"],
        pac_bayes_df=extended["pac_bayes"],
        args=args,
    )
    with args.extended_metrics_out.open("w", encoding="utf-8") as handle:
        json.dump(extended_metrics, handle, indent=2)

    print("Pipeline complete")
    print(f"Figures: {args.fig_out}")
    print(f"Tables: {args.table_out}")
    print(f"Metrics: {args.metrics_out}")
    print(f"Extended Figures: {args.extended_fig_out}")
    print(f"Extended Tables: {args.extended_table_out}")
    print(f"Extended Metrics: {args.extended_metrics_out}")


if __name__ == "__main__":
    run(parse_args())
