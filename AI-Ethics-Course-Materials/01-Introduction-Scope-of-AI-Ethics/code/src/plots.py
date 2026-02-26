"""Plotting helpers for calibration, risk-coverage, and group metrics."""

from __future__ import annotations

from typing import Optional

import matplotlib.pyplot as plt
import pandas as pd


def save_calibration_plot(
    df_bins: pd.DataFrame,
    path: str,
    title: str = "Calibration curve",
) -> None:
    if df_bins.empty:
        return
    plt.figure(figsize=(4.5, 3.0))
    plt.plot(
        df_bins["mean_score"],
        df_bins["empirical_rate"],
        marker="o",
        label="Empirical",
    )
    plt.plot([0, 1], [0, 1], linestyle="--", label="Ideal")
    plt.xlabel("Mean predicted score")
    plt.ylabel("Empirical rate")
    plt.title(title)
    plt.legend(loc="best", fontsize=7)
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()


def save_risk_coverage_plot(
    df_curve: pd.DataFrame,
    path: str,
    title: str = "Risk-coverage curve",
) -> None:
    if df_curve.empty:
        return
    plt.figure(figsize=(4.5, 3.0))
    plt.plot(
        df_curve["coverage"],
        df_curve["risk"],
        marker="o",
    )
    plt.xlabel("Coverage")
    plt.ylabel("Risk")
    plt.title(title)
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()


def save_group_metric_bar(
    df: pd.DataFrame,
    metric: str,
    path: str,
    title: Optional[str] = None,
) -> None:
    if df.empty or metric not in df.columns:
        return
    plt.figure(figsize=(4.5, 3.0))
    plt.bar(df["group"], df[metric], color="#4C72B0")
    plt.xlabel("Group")
    plt.ylabel(metric.upper())
    plt.title(title or f"Group {metric.upper()}")
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()
