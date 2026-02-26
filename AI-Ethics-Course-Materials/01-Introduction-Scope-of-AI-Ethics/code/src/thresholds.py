"""Threshold selection utilities."""

from __future__ import annotations

from typing import Dict, Iterable, Tuple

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


def group_thresholds_for_tpr(
    probs: np.ndarray,
    y_true: Iterable[int],
    groups: Iterable[str],
    target_tpr: float,
    thresholds: Iterable[float] | None = None,
) -> Dict[str, float]:
    if thresholds is None:
        thresholds = np.linspace(0.1, 0.9, 17)
    y_true = np.asarray(list(y_true)).astype(int)
    groups = np.asarray(list(groups))
    result: Dict[str, float] = {}
    for group in np.unique(groups):
        mask = groups == group
        best_t, best_gap = 0.5, float("inf")
        for t in thresholds:
            preds = threshold_predictions(probs[mask], t)
            counts = confusion_counts(y_true[mask], preds)
            tpr = metrics_from_counts(counts)["tpr"]
            gap = abs(tpr - target_tpr)
            if gap < best_gap:
                best_gap = gap
                best_t = float(t)
        result[str(group)] = best_t
    return result


def apply_group_thresholds(
    probs: np.ndarray,
    groups: Iterable[str],
    thresholds_by_group: Dict[str, float],
) -> np.ndarray:
    groups = np.asarray(list(groups))
    preds = np.zeros(len(probs), dtype=int)
    for group, threshold in thresholds_by_group.items():
        mask = groups == group
        preds[mask] = (probs[mask] >= threshold).astype(int)
    return preds
