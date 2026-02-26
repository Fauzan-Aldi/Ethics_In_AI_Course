from __future__ import annotations

from typing import Dict

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from .config import CATEGORICAL_FEATURES, NUMERIC_FEATURES, TARGET_COLUMN, PipelineConfig


def build_pipeline() -> Pipeline:
    """Build a robust baseline preprocessing + classifier pipeline."""
    numeric = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    pre = ColumnTransformer(
        transformers=[
            ("num", numeric, NUMERIC_FEATURES),
            ("cat", categorical, CATEGORICAL_FEATURES),
        ]
    )

    model = LogisticRegression(max_iter=1000, solver="lbfgs")

    return Pipeline(steps=[("pre", pre), ("model", model)])


def train_baseline(train_df: pd.DataFrame) -> Pipeline:
    X_train = train_df[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    y_train = train_df[TARGET_COLUMN]
    clf = build_pipeline()
    clf.fit(X_train, y_train)
    return clf


def predict_proba(clf: Pipeline, df: pd.DataFrame) -> np.ndarray:
    X = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    return clf.predict_proba(X)[:, 1]


def predict_label(proba: np.ndarray, threshold: float) -> np.ndarray:
    return (proba >= threshold).astype(int)


def threshold_from_quantile(proba: np.ndarray, keep_rate: float = 0.30) -> float:
    """Set threshold by target approval rate (default top 30%)."""
    q = np.clip(1.0 - keep_rate, 0.0, 1.0)
    return float(np.quantile(proba, q))


def model_summary_dict(cfg: PipelineConfig, baseline_threshold: float) -> Dict[str, object]:
    return {
        "model_type": "LogisticRegression",
        "preprocessing": {
            "numeric": NUMERIC_FEATURES,
            "categorical": CATEGORICAL_FEATURES,
        },
        "baseline_threshold": baseline_threshold,
        "seed": cfg.seed,
    }
