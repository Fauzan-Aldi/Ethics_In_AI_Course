#!/usr/bin/env python3
"""Generate a fairness report with group metrics and threshold sweeps."""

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

from src import data, metrics, thresholds
DATA_PATH = os.path.join(ROOT, "data", "compas-scores-two-years.csv")
OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    df = data.load_compas_or_synth(DATA_PATH)
    X = df[["age", "priors_count", "juv_fel_count"]]
    y = df["two_year_recid"]
    g = df["race"]
    X_tr, X_te, y_tr, y_te, g_te = train_test_split(
        X, y, g, test_size=0.3, random_state=7, stratify=y
    )
    model = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
    probs = model.predict_proba(X_te)[:, 1]
    preds = metrics.threshold_predictions(probs, threshold=0.5)

    report_df = pd.DataFrame(
        {
            "y_true": y_te.values,
            "pred": preds,
            "group": g_te.values,
        }
    )
    group_metrics = metrics.group_metrics(
        report_df, "y_true", "pred", "group"
    )
    group_metrics.to_csv(
        os.path.join(OUT_DIR, "fairness_group_metrics.csv"),
        index=False,
    )

    sweep_df = thresholds.threshold_sweep(
        probs, y_te.values, thresholds=np.linspace(0.1, 0.9, 17)
    )
    sweep_df.to_csv(
        os.path.join(OUT_DIR, "threshold_sweep.csv"),
        index=False,
    )


if __name__ == "__main__":
    main()
