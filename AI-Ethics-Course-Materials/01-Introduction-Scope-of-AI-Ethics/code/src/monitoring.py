"""Monitoring snapshot utilities."""

from __future__ import annotations

from typing import Dict, Iterable, List

import numpy as np
import pandas as pd

from . import metrics, shift

try:
    from scipy.stats import ks_2samp
except ImportError:  # pragma: no cover - optional dependency
    ks_2samp = None


def snapshot_metrics(
    y_true: Iterable[int],
    probs: np.ndarray,
    threshold: float = 0.5,
) -> Dict[str, float]:
    preds = metrics.threshold_predictions(probs, threshold)
    overall = metrics.overall_metrics(y_true, preds)
    return {
        "accuracy": overall["accuracy"],
        "tpr": overall["tpr"],
        "fpr": overall["fpr"],
        "avg_score": float(np.mean(probs)),
        "base_rate": float(np.mean(np.asarray(list(y_true)))),
        "n_samples": float(len(probs)),
    }


def ks_distance(
    train_vals: Iterable[float],
    deploy_vals: Iterable[float],
) -> float:
    train_vals = np.asarray(list(train_vals))
    deploy_vals = np.asarray(list(deploy_vals))
    if len(train_vals) == 0 or len(deploy_vals) == 0:
        return float("nan")
    if ks_2samp is None:
        combined = np.sort(np.concatenate([train_vals, deploy_vals]))
        cdf_train = np.searchsorted(
            np.sort(train_vals), combined, side="right"
        ) / len(train_vals)
        cdf_deploy = np.searchsorted(
            np.sort(deploy_vals), combined, side="right"
        ) / len(deploy_vals)
        return float(np.max(np.abs(cdf_train - cdf_deploy)))
    return float(ks_2samp(train_vals, deploy_vals).statistic)


def drift_summary(
    train_vals: Iterable[float],
    deploy_vals: Iterable[float],
    bins: Iterable[float],
) -> Dict[str, float]:
    psi = shift.population_stability_index(
        train_vals, deploy_vals, bins
    )
    ks = ks_distance(train_vals, deploy_vals)
    return {"psi": psi, "ks": ks}


def feature_drift_report(
    train_df: pd.DataFrame,
    deploy_df: pd.DataFrame,
    features: Iterable[str],
    bins: int = 10,
) -> pd.DataFrame:
    rows: List[Dict[str, float]] = []
    for feat in features:
        train_vals = train_df[feat].to_numpy()
        deploy_vals = deploy_df[feat].to_numpy()
        hist_bins = np.histogram_bin_edges(train_vals, bins=bins)
        summary = drift_summary(train_vals, deploy_vals, hist_bins)
        rows.append({"feature": feat, **summary})
    return pd.DataFrame(rows)


def rolling_window_metrics(
    y_true: Iterable[int],
    probs: np.ndarray,
    window: int = 200,
    threshold: float = 0.5,
) -> pd.DataFrame:
    y_true = np.asarray(list(y_true))
    probs = np.asarray(probs)
    rows = []
    for start in range(0, len(probs), window):
        end = min(start + window, len(probs))
        if end - start < 2:
            continue
        snapshot = snapshot_metrics(
            y_true[start:end], probs[start:end], threshold
        )
        snapshot["start"] = int(start)
        snapshot["end"] = int(end)
        rows.append(snapshot)
    return pd.DataFrame(rows)
