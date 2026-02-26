from __future__ import annotations

import numpy as np
import pandas as pd

from .config import CATEGORICAL_FEATURES, NUMERIC_FEATURES, TARGET_COLUMN
from .metrics import classification_metrics
from .modeling import predict_label, predict_proba


def _add_missingness(df: pd.DataFrame, frac: float, rng: np.random.Generator) -> pd.DataFrame:
    out = df.copy()
    for col in NUMERIC_FEATURES:
        mask = rng.random(len(out)) < frac
        out.loc[mask, col] = np.nan
    return out


def _add_gaussian_noise(df: pd.DataFrame, scale: float, rng: np.random.Generator) -> pd.DataFrame:
    out = df.copy()
    for col in NUMERIC_FEATURES:
        out[col] = out[col].astype(float) + rng.normal(0.0, scale, len(out))
    return out


def _covariate_shift(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["years_exp"] = np.clip(out["years_exp"] * 1.18, 0.0, 30.0)
    out["test_score"] = np.clip(out["test_score"] * 0.94 + 1.5, 0.0, 100.0)
    out["portfolio_score"] = np.clip(out["portfolio_score"] * 0.92 + 3.0, 0.0, 100.0)
    return out


def _label_corruption(df: pd.DataFrame, frac: float, rng: np.random.Generator) -> pd.DataFrame:
    out = df.copy()
    flip = rng.random(len(out)) < frac
    out.loc[flip, TARGET_COLUMN] = 1 - out.loc[flip, TARGET_COLUMN]
    return out


def _adversarial_proxy(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    # Simulate strategic inflation of one feature with hidden quality reduction.
    out["portfolio_score"] = np.clip(out["portfolio_score"] + 7.0, 0.0, 100.0)
    out["test_score"] = np.clip(out["test_score"] - 3.0, 0.0, 100.0)
    return out


def run_robustness_suite(clf, test_df: pd.DataFrame, threshold: float, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    scenarios = {
        "iid": test_df,
        "missingness_15pct": _add_missingness(test_df, frac=0.15, rng=rng),
        "gaussian_noise": _add_gaussian_noise(test_df, scale=2.2, rng=rng),
        "covariate_shift": _covariate_shift(test_df),
        "label_corruption_20pct": _label_corruption(test_df, frac=0.20, rng=rng),
        "adversarial_proxy": _adversarial_proxy(test_df),
    }

    rows = []
    for scenario, scenario_df in scenarios.items():
        proba = predict_proba(clf, scenario_df)
        yhat = predict_label(proba, threshold)
        y = scenario_df[TARGET_COLUMN].to_numpy()
        metrics = classification_metrics(y_true=y, proba=proba, y_pred=yhat)
        rows.append(
            {
                "scenario": scenario,
                "auroc": metrics["auroc"],
                "average_precision": metrics["average_precision"],
                "brier": metrics["brier"],
                "ece": metrics["ece"],
                "f1": metrics["f1"],
            }
        )

    return pd.DataFrame(rows)
