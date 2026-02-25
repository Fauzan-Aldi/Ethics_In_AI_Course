#!/usr/bin/env python3
"""Generate reproducible artifacts for Topic 12 AI regulation and governance."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List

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

SOURCE_CUTOFF_DATE = "2026-02-25"


@dataclass
class PipelineArgs:
    framework_data: Path
    enforcement_data: Path
    fig_out: Path
    table_out: Path
    metrics_out: Path
    seed: int


def parse_args() -> PipelineArgs:
    parser = argparse.ArgumentParser(description="Generate regulation/governance artifacts")
    parser.add_argument("--framework-data", required=True)
    parser.add_argument("--enforcement-data", required=True)
    parser.add_argument("--fig-out", required=True)
    parser.add_argument("--table-out", required=True)
    parser.add_argument("--metrics-out", required=True)
    parser.add_argument("--seed", type=int, default=42)
    ns = parser.parse_args()
    return PipelineArgs(
        framework_data=Path(ns.framework_data),
        enforcement_data=Path(ns.enforcement_data),
        fig_out=Path(ns.fig_out),
        table_out=Path(ns.table_out),
        metrics_out=Path(ns.metrics_out),
        seed=ns.seed,
    )


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def validate_columns(df: pd.DataFrame, required: List[str], name: str) -> None:
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"{name} missing required columns: {missing}")


def normalize_frameworks(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["effective_date"] = pd.to_datetime(df["effective_date"], format="%Y-%m-%d", errors="raise")
    df["max_fine_amount"] = pd.to_numeric(df["max_fine_amount"], errors="coerce").fillna(0.0)
    df["binding_level"] = df["binding_level"].str.lower().str.strip()
    df["risk_tier_model"] = df["risk_tier_model"].str.lower().str.strip()
    df["binding_score"] = df["binding_level"].map({"voluntary": 0, "hybrid": 1, "binding": 2}).fillna(0)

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
    df["year"] = pd.to_numeric(df["year"], errors="coerce").astype(int)
    df["penalty_amount"] = pd.to_numeric(df["penalty_amount"], errors="coerce").fillna(0.0)
    df["penalty_amount_usd_millions"] = pd.to_numeric(df["penalty_amount_usd_millions"], errors="coerce").fillna(0.0)
    return df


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
            "RiskTierModel": (framework_df["risk_tier_model"] == "yes").astype(int).to_numpy(),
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
    by_sector = (
        enforcement_df.groupby("sector", as_index=False)["action_id"].count().rename(columns={"action_id": "action_count"})
    )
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

    x_positions = np.linspace(0.08, 0.92, len(framework_df))
    y = 0.55

    for idx, (_, row) in enumerate(framework_df.sort_values("binding_score", ascending=False).iterrows()):
        x = x_positions[idx]
        label = f"{row['jurisdiction']}\n{row['binding_level'].title()}\n{row['conformity_assessment_mode'][:36]}..."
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
        if idx < len(framework_df) - 1:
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

    certification_table = framework_df[
        ["jurisdiction", "instrument_name", "conformity_assessment_mode", "primary_enforcer"]
    ].copy()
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


def build_metrics(framework_df: pd.DataFrame, enforcement_df: pd.DataFrame, args: PipelineArgs) -> Dict[str, object]:
    key_metrics = {
        "framework_count": int(framework_df.shape[0]),
        "binding_framework_count": int((framework_df["binding_score"] == 2).sum()),
        "voluntary_framework_count": int((framework_df["binding_score"] == 0).sum()),
        "frameworks_with_risk_tier_model": int((framework_df["risk_tier_model"] == "yes").sum()),
        "enforcement_action_count": int(enforcement_df.shape[0]),
        "enforcement_total_penalty_usd_millions": float(enforcement_df["penalty_amount_usd_millions"].sum()),
        "max_observed_penalty_usd_millions": float(enforcement_df["penalty_amount_usd_millions"].max()),
    }

    payload = {
        "run_date_utc": datetime.now(timezone.utc).isoformat(),
        "seed": args.seed,
        "input_row_counts": {
            "regulatory_frameworks_master": int(framework_df.shape[0]),
            "enforcement_actions_sample": int(enforcement_df.shape[0]),
        },
        "generated_figures": FIGURE_FILES,
        "generated_tables": TABLE_BASE_NAMES,
        "key_metrics": key_metrics,
        "source_cutoff_date": SOURCE_CUTOFF_DATE,
    }
    return payload


def run(args: PipelineArgs) -> None:
    np.random.seed(args.seed)

    ensure_dir(args.fig_out)
    ensure_dir(args.table_out)
    ensure_dir(args.metrics_out.parent)

    framework_df = pd.read_csv(args.framework_data)
    enforcement_df = pd.read_csv(args.enforcement_data)

    validate_columns(framework_df, REQUIRED_FRAMEWORK_COLUMNS, "regulatory_frameworks_master.csv")
    validate_columns(enforcement_df, REQUIRED_ENFORCEMENT_COLUMNS, "enforcement_actions_sample.csv")

    framework_df = normalize_frameworks(framework_df)
    enforcement_df = normalize_enforcement(enforcement_df)

    figure_regime_bindingness(framework_df, args.fig_out)
    figure_obligation_heatmap(framework_df, args.fig_out)
    figure_penalty_ceiling(framework_df, args.fig_out)
    figure_enforcement_by_year(enforcement_df, args.fig_out)
    figure_enforcement_by_sector(enforcement_df, args.fig_out)
    figure_certification_pathway(framework_df, args.fig_out)
    figure_timeline(framework_df, args.fig_out)
    figure_policy_gap(framework_df, args.fig_out)

    build_tables(framework_df, enforcement_df, args.table_out)

    metrics = build_metrics(framework_df, enforcement_df, args)
    with args.metrics_out.open("w", encoding="utf-8") as handle:
        json.dump(metrics, handle, indent=2)

    print("Pipeline complete")
    print(f"Figures: {args.fig_out}")
    print(f"Tables: {args.table_out}")
    print(f"Metrics: {args.metrics_out}")


if __name__ == "__main__":
    run(parse_args())
