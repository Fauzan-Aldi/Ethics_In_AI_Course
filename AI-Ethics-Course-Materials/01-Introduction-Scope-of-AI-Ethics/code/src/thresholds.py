"""Threshold selection utilities."""

from __future__ import annotations

from typing import Iterable, Tuple

import numpy as np
import pandas as pd

from .metrics import confusion_counts, metrics_from_counts, threshold_predictions


def cost_sensitive_threshold(
    probs: np.ndarray,
    y_true: Iterable[int],
    fp_cost: float,
    fn_cost: float,
    thresholds: Iterable[float] | None = None,
) -> Tuple[float, pd.DataFrame]:
    if thresholds is None:
        thresholds = np.linspace(0.1, 0.9, 17)
    y_true = np.asarray(y_true).astype(int)
    rows = []
    for t in thresholds:
        preds = threshold_predictions(probs, t)
        counts = confusion_counts(y_true, preds)
        cost = fp_cost * counts["fp"] + fn_cost * counts["fn"]
        rows.append({"threshold": t, "cost": cost, **counts})
    df = pd.DataFrame(rows)
    best_row = df.loc[df["cost"].idxmin()]
    return float(best_row["threshold"]), df


def threshold_sweep(
    probs: np.ndarray,
    y_true: Iterable[int],
    thresholds: Iterable[float] | None = None,
) -> pd.DataFrame:
    if thresholds is None:
        thresholds = np.linspace(0.1, 0.9, 17)
    y_true = np.asarray(y_true).astype(int)
    rows = []
    for t in thresholds:
        preds = threshold_predictions(probs, t)
        counts = confusion_counts(y_true, preds)
        row = {"threshold": t, **counts, **metrics_from_counts(counts)}
        rows.append(row)
    return pd.DataFrame(rows)
