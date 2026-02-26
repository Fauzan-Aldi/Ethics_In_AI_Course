"""Calibration utilities and temperature scaling."""

from __future__ import annotations

from typing import Iterable, Tuple

import numpy as np
import pandas as pd


def _logit(p: np.ndarray) -> np.ndarray:
    p = np.clip(p, 1e-6, 1.0 - 1e-6)
    return np.log(p / (1.0 - p))


def _sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-z))


def calibration_bins(
    probs: np.ndarray,
    y_true: Iterable[int],
    bins: np.ndarray,
) -> pd.DataFrame:
    y_true = np.asarray(y_true).astype(int)
    bin_ids = np.digitize(probs, bins) - 1
    rows = []
    for b in range(len(bins) - 1):
        idx = bin_ids == b
        if idx.sum() == 0:
            continue
        rows.append(
            {
                "bin": b,
                "count": int(idx.sum()),
                "mean_score": float(probs[idx].mean()),
                "empirical_rate": float(y_true[idx].mean()),
            }
        )
    return pd.DataFrame(rows)


def expected_calibration_error(
    probs: np.ndarray,
    y_true: Iterable[int],
    bins: np.ndarray,
) -> float:
    df = calibration_bins(probs, y_true, bins)
    if df.empty:
        return float("nan")
    total = df["count"].sum()
    gap = (df["mean_score"] - df["empirical_rate"]).abs()
    return float((df["count"] / total * gap).sum())


def temperature_scale(
    probs: np.ndarray,
    y_true: Iterable[int],
    temps: np.ndarray = None,
) -> Tuple[float, np.ndarray]:
    if temps is None:
        temps = np.linspace(0.5, 3.0, 26)
    y_true = np.asarray(y_true).astype(int)
    logits = _logit(probs)
    best_t, best_loss = 1.0, float("inf")
    for t in temps:
        scaled = _sigmoid(logits / t)
        loss = -np.mean(
            y_true * np.log(scaled + 1e-6)
            + (1 - y_true) * np.log(1 - scaled + 1e-6)
        )
        if loss < best_loss:
            best_loss = loss
            best_t = float(t)
    scaled_probs = _sigmoid(logits / best_t)
    return best_t, scaled_probs
