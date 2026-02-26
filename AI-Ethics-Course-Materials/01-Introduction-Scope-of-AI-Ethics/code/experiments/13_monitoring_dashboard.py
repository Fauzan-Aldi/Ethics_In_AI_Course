#!/usr/bin/env python3
"""Generate monitoring snapshots and drift reports."""

from __future__ import annotations

import os
import sys

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import data, monitoring


DATA_PATH = os.path.join(ROOT, "data", "compas-scores-two-years.csv")
OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    df = data.load_compas_or_synth(DATA_PATH)
    train_df, deploy_df = train_test_split(
        df, test_size=0.4, random_state=13
    )
    deploy_df = deploy_df.copy()
    deploy_df["age"] = np.clip(deploy_df["age"] + 3, 18, 70)
    deploy_df["priors_count"] = np.clip(
        deploy_df["priors_count"] + 1, 0, None
    )

    X_tr = train_df[["age", "priors_count", "juv_fel_count"]]
    y_tr = train_df["two_year_recid"].to_numpy()
    X_dep = deploy_df[["age", "priors_count", "juv_fel_count"]]
    y_dep = deploy_df["two_year_recid"].to_numpy()

    model = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
    probs = model.predict_proba(X_dep)[:, 1]

    drift = monitoring.feature_drift_report(
        train_df,
        deploy_df,
        ["age", "priors_count", "juv_fel_count"],
        bins=8,
    )
    drift.to_csv(
        os.path.join(OUT_DIR, "feature_drift_report.csv"),
        index=False,
    )

    rolling = monitoring.rolling_window_metrics(
        y_dep, probs, window=200, threshold=0.5
    )
    rolling.to_csv(
        os.path.join(OUT_DIR, "rolling_metrics.csv"),
        index=False,
    )


if __name__ == "__main__":
    main()
