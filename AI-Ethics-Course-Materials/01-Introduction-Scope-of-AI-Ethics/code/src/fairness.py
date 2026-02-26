"""Fairness summary utilities."""

from __future__ import annotations

from typing import Dict

import numpy as np
import pandas as pd

from . import metrics


def demographic_parity_rates(
    df: pd.DataFrame,
    y_pred_col: str,
    group_col: str,
) -> pd.DataFrame:
    rows = []
    for group, sub in df.groupby(group_col):
        rows.append(
            {
                "group": group,
                "positive_rate": float(sub[y_pred_col].mean()),
                "n": int(len(sub)),
            }
        )
    return pd.DataFrame(rows).sort_values("group").reset_index(drop=True)


def disparity_gap(values: np.ndarray) -> float:
    if len(values) == 0:
        return float("nan")
    return float(np.max(values) - np.min(values))


def disparity_ratio(values: np.ndarray) -> float:
    if len(values) == 0:
        return float("nan")
    vmax = np.max(values)
    vmin = np.min(values)
    if vmax == 0:
        return float("nan")
    return float(vmin / vmax)


def fairness_summary(
    df: pd.DataFrame,
    y_true_col: str,
    y_pred_col: str,
    group_col: str,
) -> Dict[str, float]:
    group_df = metrics.group_metrics(
        df, y_true_col, y_pred_col, group_col
    )
    dp_df = demographic_parity_rates(df, y_pred_col, group_col)
    summary = {
        "tpr_gap": disparity_gap(group_df["tpr"].to_numpy()),
        "fpr_gap": disparity_gap(group_df["fpr"].to_numpy()),
        "ppv_gap": disparity_gap(group_df["ppv"].to_numpy()),
        "dp_gap": disparity_gap(dp_df["positive_rate"].to_numpy()),
        "dp_ratio": disparity_ratio(
            dp_df["positive_rate"].to_numpy()
        ),
    }
    return summary
