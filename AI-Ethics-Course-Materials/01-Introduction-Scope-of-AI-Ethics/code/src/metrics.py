"""Metrics and fairness utilities."""

from __future__ import annotations

from typing import Dict, Iterable, Optional

import numpy as np
import pandas as pd


def _safe_div(num: float, denom: float) -> float:
    return float(num) / float(denom) if denom else float("nan")


def threshold_predictions(
    probs: np.ndarray,
    threshold: float = 0.5,
) -> np.ndarray:
    return (probs >= threshold).astype(int)


def confusion_counts(
    y_true: Iterable[int],
    y_pred: Iterable[int],
) -> Dict[str, int]:
    y_true = np.asarray(y_true).astype(int)
    y_pred = np.asarray(y_pred).astype(int)
    tp = int(((y_true == 1) & (y_pred == 1)).sum())
    fp = int(((y_true == 0) & (y_pred == 1)).sum())
    tn = int(((y_true == 0) & (y_pred == 0)).sum())
    fn = int(((y_true == 1) & (y_pred == 0)).sum())
    return {"tp": tp, "fp": fp, "tn": tn, "fn": fn}


def metrics_from_counts(counts: Dict[str, int]) -> Dict[str, float]:
    tp = counts["tp"]
    fp = counts["fp"]
    tn = counts["tn"]
    fn = counts["fn"]
    return {
        "tpr": _safe_div(tp, tp + fn),
        "fpr": _safe_div(fp, fp + tn),
        "ppv": _safe_div(tp, tp + fp),
        "npv": _safe_div(tn, tn + fn),
        "fnr": _safe_div(fn, fn + tp),
        "tnr": _safe_div(tn, tn + fp),
        "accuracy": _safe_div(tp + tn, tp + tn + fp + fn),
    }


def group_metrics(
    df: pd.DataFrame,
    y_true_col: str,
    y_pred_col: str,
    group_col: str,
) -> pd.DataFrame:
    rows = []
    for group, sub in df.groupby(group_col):
        counts = confusion_counts(sub[y_true_col], sub[y_pred_col])
        row = {"group": group, **counts, **metrics_from_counts(counts)}
        row["base_rate"] = _safe_div(
            int(sub[y_true_col].sum()),
            len(sub),
        )
        rows.append(row)
    return pd.DataFrame(rows).sort_values("group").reset_index(drop=True)


def overall_metrics(
    y_true: Iterable[int],
    y_pred: Iterable[int],
) -> Dict[str, float]:
    counts = confusion_counts(y_true, y_pred)
    return metrics_from_counts(counts)


def risk_coverage_curve(
    probs: np.ndarray,
    y_true: np.ndarray,
    thresholds: Optional[np.ndarray] = None,
) -> pd.DataFrame:
    if thresholds is None:
        thresholds = np.linspace(0.5, 0.95, 10)
    rows = []
    conf = np.maximum(probs, 1.0 - probs)
    for t in thresholds:
        keep = conf >= t
        if keep.sum() == 0:
            continue
        preds = (probs[keep] >= 0.5).astype(int)
        err = (preds != y_true[keep]).mean()
        rows.append({"coverage": keep.mean(), "risk": err, "threshold": t})
    return pd.DataFrame(rows)
