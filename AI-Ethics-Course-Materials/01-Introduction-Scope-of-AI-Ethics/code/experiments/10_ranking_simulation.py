#!/usr/bin/env python3
"""Simulate ranking metrics and exposure by group."""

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

from src import data, ranking


DATA_PATH = os.path.join(ROOT, "data", "compas-scores-two-years.csv")
OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    df = data.load_compas_or_synth(DATA_PATH)
    X = df[["age", "priors_count", "juv_fel_count"]]
    y = df["two_year_recid"].to_numpy()
    g = df["race"].to_numpy()
    X_tr, X_te, y_tr, y_te, g_te = train_test_split(
        X, y, g, test_size=0.3, random_state=7, stratify=y
    )
    model = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
    scores = model.predict_proba(X_te)[:, 1]

    rows = []
    exposure_rows = []
    for k in [10, 50, 100, 200]:
        rows.append(
            {
                "k": k,
                "precision_at_k": ranking.precision_at_k(
                    scores, y_te, k
                ),
                "recall_at_k": ranking.recall_at_k(scores, y_te, k),
                "ndcg_at_k": ranking.ndcg_at_k(scores, y_te, k),
            }
        )
        exposure = ranking.exposure_by_group(scores, g_te, k)
        for group, value in exposure.items():
            exposure_rows.append(
                {"k": k, "group": group, "exposure": value}
            )

    pd.DataFrame(rows).to_csv(
        os.path.join(OUT_DIR, "ranking_summary.csv"),
        index=False,
    )
    pd.DataFrame(exposure_rows).to_csv(
        os.path.join(OUT_DIR, "ranking_exposure.csv"),
        index=False,
    )


if __name__ == "__main__":
    main()
