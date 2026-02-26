"""Robustness stress testing utilities."""

from __future__ import annotations

from typing import Iterable, List

import numpy as np
import pandas as pd


def add_gaussian_noise(
    X: pd.DataFrame, sigma: float, seed: int = 7
) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    noise = rng.normal(0.0, sigma, size=X.shape)
    return pd.DataFrame(X.values + noise, columns=X.columns)


def apply_missingness(
    X: pd.DataFrame,
    frac: float,
    fill_value: float = 0.0,
    seed: int = 7,
) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    X_mod = X.copy()
    mask = rng.random(X_mod.shape) < frac
    X_mod.values[mask] = fill_value
    return X_mod


def flip_labels(y: np.ndarray, rate: float, seed: int = 7) -> np.ndarray:
    rng = np.random.default_rng(seed)
    y_mod = y.copy().astype(int)
    flip = rng.random(len(y_mod)) < rate
    y_mod[flip] = 1 - y_mod[flip]
    return y_mod


def _accuracy(y_true: np.ndarray, scores: np.ndarray) -> float:
    preds = (scores >= 0.5).astype(int)
    return float((preds == y_true).mean())


def evaluate_noise_robustness(
    model,
    X: pd.DataFrame,
    y: np.ndarray,
    noise_levels: Iterable[float],
) -> pd.DataFrame:
    rows: List[dict] = []
    for sigma in noise_levels:
        X_noisy = add_gaussian_noise(X, sigma=sigma)
        if hasattr(model, "predict_proba"):
            scores = model.predict_proba(X_noisy)[:, 1]
        else:
            scores = model.predict(X_noisy)
        acc = _accuracy(y, scores)
        rows.append({"sigma": float(sigma), "accuracy": acc})
    return pd.DataFrame(rows)
