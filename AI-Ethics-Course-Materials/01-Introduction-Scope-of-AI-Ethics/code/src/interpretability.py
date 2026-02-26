"""Interpretability utilities for simple models."""

from __future__ import annotations

from typing import Iterable, List

import numpy as np
import pandas as pd


def _predict_scores(model, X: pd.DataFrame) -> np.ndarray:
    if hasattr(model, "predict_proba"):
        return model.predict_proba(X)[:, 1]
    return model.predict(X)


def linear_coefficients(model, feature_names: Iterable[str]) -> pd.DataFrame:
    coefs = getattr(model, "coef_", None)
    if coefs is None:
        raise ValueError("Model does not expose coef_.")
    if coefs.ndim > 1:
        coefs = coefs[0]
    df = pd.DataFrame(
        {
            "feature": list(feature_names),
            "coefficient": coefs,
        }
    )
    df["abs_coefficient"] = df["coefficient"].abs()
    return df.sort_values("abs_coefficient", ascending=False)


def _score_metric(
    y_true: np.ndarray,
    scores: np.ndarray,
    metric: str,
) -> float:
    y_true = y_true.astype(int)
    if metric == "accuracy":
        preds = (scores >= 0.5).astype(int)
        return float((preds == y_true).mean())
    if metric == "mse":
        return float(((scores - y_true) ** 2).mean())
    raise ValueError(f"Unsupported metric: {metric}")


def permutation_importance(
    model,
    X: pd.DataFrame,
    y: np.ndarray,
    metric: str = "accuracy",
    n_repeats: int = 5,
    seed: int = 7,
) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    baseline = _score_metric(y, _predict_scores(model, X), metric)
    rows: List[dict] = []
    for col in X.columns:
        scores = []
        for _ in range(n_repeats):
            X_perm = X.copy()
            X_perm[col] = rng.permutation(X_perm[col].values)
            score = _score_metric(y, _predict_scores(model, X_perm), metric)
            scores.append(baseline - score)
        rows.append(
            {
                "feature": col,
                "importance_mean": float(np.mean(scores)),
                "importance_std": float(np.std(scores, ddof=1)),
            }
        )
    return pd.DataFrame(rows).sort_values(
        "importance_mean", ascending=False
    )


def partial_dependence(
    model,
    X: pd.DataFrame,
    feature: str,
    grid: Iterable[float],
) -> pd.DataFrame:
    rows = []
    for val in grid:
        X_mod = X.copy()
        X_mod[feature] = val
        preds = _predict_scores(model, X_mod)
        rows.append({"value": float(val), "mean_pred": float(preds.mean())})
    return pd.DataFrame(rows)
