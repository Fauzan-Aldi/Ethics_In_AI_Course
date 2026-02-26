"""Derived metrics and tabular summaries for the AI-at-scale project."""

from __future__ import annotations

from typing import Dict

import numpy as np
import pandas as pd


def macro_summary(country_panel: pd.DataFrame) -> pd.DataFrame:
    """Yearly macro summary used by report and notebook."""

    summary = (
        country_panel.groupby("year", as_index=False)
        .agg(
            avg_adoption=("ai_adoption_index", "mean"),
            avg_gini=("gini", "mean"),
            avg_theil=("theil", "mean"),
            total_gdp_t=("gdp_trillions_usd", "sum"),
            total_dc_tco2=("data_center_tco2", "sum"),
            avg_entry_hiring=("entry_hiring_index", "mean"),
            avg_policy_readiness=("policy_readiness_index", "mean"),
        )
        .sort_values("year")
    )

    return summary


def concentration_metrics(compute_stack: pd.DataFrame) -> pd.DataFrame:
    """Cross-country concentration metrics for compute stack governance."""

    latest_year = int(compute_stack["year"].max())
    latest = compute_stack[compute_stack["year"] == latest_year]

    cloud_top3 = latest["cloud_top3_share"].mean()
    accel_top2 = latest["accelerator_top2_share"].mean()
    fab_dep = latest["fab_dependency_share"].mean()
    hhi_cloud = latest["hhi_cloud"].mean()
    hhi_accel = latest["hhi_accelerators"].mean()

    def interpretation(hhi: float) -> str:
        if hhi >= 2500:
            return "High concentration"
        if hhi >= 1500:
            return "Moderate concentration"
        return "Low concentration"

    rows = [
        {
            "market": "Cloud Infrastructure",
            "top_share": round(float(cloud_top3), 4),
            "hhi": round(float(hhi_cloud), 2),
            "interpretation": interpretation(float(hhi_cloud)),
        },
        {
            "market": "AI Accelerators",
            "top_share": round(float(accel_top2), 4),
            "hhi": round(float(hhi_accel), 2),
            "interpretation": interpretation(float(hhi_accel)),
        },
        {
            "market": "Advanced Foundry Dependency",
            "top_share": round(float(fab_dep), 4),
            "hhi": round(float(1800 + 2800 * fab_dep), 2),
            "interpretation": interpretation(float(1800 + 2800 * fab_dep)),
        },
    ]
    return pd.DataFrame(rows)


def emissions_scenarios(policy_scenarios: pd.DataFrame) -> pd.DataFrame:
    """Scenario-level ecological magnitudes for reporting table."""

    latest_year = int(policy_scenarios["year"].max())
    latest = policy_scenarios[policy_scenarios["year"] == latest_year].copy()
    latest["training_tco2"] = latest["data_center_tco2"] * np.array([0.0075] * len(latest))
    latest["inference_tco2"] = latest["data_center_tco2"] * np.array([0.9925] * len(latest))

    cols = ["scenario", "training_tco2", "inference_tco2", "data_center_tco2"]
    out = latest[cols].copy()
    for col in cols[1:]:
        out[col] = out[col].astype(float).round(2)
    return out.sort_values("scenario").reset_index(drop=True)


def labor_transition_metrics(country_panel: pd.DataFrame, occupations: pd.DataFrame) -> pd.DataFrame:
    """Labor transition summary by year and occupational pressure."""

    occ_risk = occupations[["occupation", "exposure_index", "entry_level_share", "displacement_risk_index"]].copy()
    occ_risk["career_ladder_pressure"] = occ_risk["exposure_index"] * occ_risk["entry_level_share"]

    top_occ = occ_risk.sort_values("career_ladder_pressure", ascending=False).head(5)[
        ["occupation", "career_ladder_pressure", "displacement_risk_index"]
    ]

    yearly = (
        country_panel.groupby("year", as_index=False)
        .agg(
            avg_entry_hiring=("entry_hiring_index", "mean"),
            avg_unemployment=("unemployment_rate_pct", "mean"),
            avg_wage_share=("wage_share_pct", "mean"),
            avg_gini=("gini", "mean"),
        )
        .sort_values("year")
    )

    yearly["career_ladder_stress_index"] = (
        (100.0 - yearly["avg_entry_hiring"]) * 0.6 + yearly["avg_unemployment"] * 2.2 + yearly["avg_gini"] * 35.0
    )

    top_occ_summary = "; ".join(
        [
            f"{row.occupation} (pressure={row.career_ladder_pressure:.2f})"
            for row in top_occ.itertuples(index=False)
        ]
    )
    yearly["top_risk_occupations"] = top_occ_summary

    return yearly.round(4)


def policy_scorecard(
    country_panel: pd.DataFrame,
    compute_stack: pd.DataFrame,
    policy_scenarios: pd.DataFrame,
) -> pd.DataFrame:
    """Policy scorecard with simple threshold-based status flags."""

    latest_year = int(country_panel["year"].max())
    cp = country_panel[country_panel["year"] == latest_year]
    cs = compute_stack[compute_stack["year"] == latest_year]
    ps = policy_scenarios[policy_scenarios["year"] == latest_year]

    indicators: Dict[str, Dict[str, float | str]] = {
        "Labor transition readiness": {
            "value": float(cp["entry_hiring_index"].mean()),
            "target": 85.0,
            "direction": "higher",
            "note": "Tracks entry-level pathway health.",
        },
        "Distribution pressure": {
            "value": float(cp["gini"].mean()),
            "target": 0.42,
            "direction": "lower",
            "note": "Signals inequality pressure from adoption and rents.",
        },
        "Compute concentration": {
            "value": float(cs["hhi_cloud"].mean()),
            "target": 2200.0,
            "direction": "lower",
            "note": "Lower HHI implies healthier competition and portability.",
        },
        "Ecology pressure": {
            "value": float(cp["data_center_tco2"].mean()),
            "target": float(ps[ps["scenario"] == "green_transition"]["data_center_tco2"].mean()),
            "direction": "lower",
            "note": "Compares baseline trajectory to cleaner transition pathway.",
        },
        "Governance capacity": {
            "value": float(cp["policy_readiness_index"].mean()),
            "target": 70.0,
            "direction": "higher",
            "note": "Measures policy + institutional implementation readiness.",
        },
    }

    rows = []
    for domain, meta in indicators.items():
        value = float(meta["value"])
        target = float(meta["target"])
        direction = str(meta["direction"])

        if direction == "higher":
            gap = value - target
            status = "On track" if gap >= 0 else "Needs action"
        else:
            gap = target - value
            status = "On track" if gap >= 0 else "Needs action"

        rows.append(
            {
                "domain": domain,
                "value": round(value, 4),
                "target": round(target, 4),
                "gap_vs_target": round(gap, 4),
                "status": status,
                "why_it_matters": str(meta["note"]),
            }
        )

    return pd.DataFrame(rows)


def scenario_matrix(policy_scenarios: pd.DataFrame) -> pd.DataFrame:
    """Compact scenario matrix for policy stress-test interpretation."""

    grouped = (
        policy_scenarios.groupby("scenario", as_index=False)
        .agg(
            adoption_mean=("adoption_index", "mean"),
            gdp_mean=("gdp_trillions_usd", "mean"),
            gini_mean=("gini", "mean"),
            co2_mean=("data_center_tco2", "mean"),
            entry_hiring_mean=("entry_hiring_index", "mean"),
        )
        .sort_values("scenario")
    )

    grouped["inclusive_growth_score"] = (
        grouped["gdp_mean"] * (1.0 - grouped["gini_mean"]) * (grouped["entry_hiring_mean"] / 100.0)
    )
    grouped["ecology_adjusted_score"] = grouped["inclusive_growth_score"] / (1.0 + grouped["co2_mean"] / 1e8)

    return grouped.round(4)
