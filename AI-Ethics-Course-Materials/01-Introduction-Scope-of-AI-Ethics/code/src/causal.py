"""Causal effect estimation helpers."""

from __future__ import annotations

from typing import Iterable, Tuple

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression


def difference_in_means(
    treatment: Iterable[int], outcome: Iterable[float]
) -> float:
    t = np.asarray(list(treatment)).astype(int)
    y = np.asarray(list(outcome)).astype(float)
    return float(y[t == 1].mean() - y[t == 0].mean())


def propensity_score_ate(
    X: pd.DataFrame,
    treatment: Iterable[int],
    outcome: Iterable[float],
) -> Tuple[float, np.ndarray]:
    t = np.asarray(list(treatment)).astype(int)
    y = np.asarray(list(outcome)).astype(float)
    model = LogisticRegression(max_iter=1000)
    model.fit(X, t)
    propensity = model.predict_proba(X)[:, 1]
    propensity = np.clip(propensity, 0.01, 0.99)
    weights = t / propensity + (1 - t) / (1 - propensity)
    ate = float(np.average(y * (t - (1 - t)), weights=weights))
    return ate, propensity
