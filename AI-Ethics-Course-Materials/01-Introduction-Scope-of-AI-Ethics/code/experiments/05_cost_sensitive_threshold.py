#!/usr/bin/env python3
"""Find cost-sensitive thresholds for deployment."""

from __future__ import annotations

import os
import sys

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import data, thresholds
DATA_PATH = os.path.join(ROOT, "data", "compas-scores-two-years.csv")
OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    df = data.load_compas_or_synth(DATA_PATH)
    X = df[["age", "priors_count", "juv_fel_count"]]
    y = df["two_year_recid"]
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.3, random_state=7, stratify=y
    )
    model = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
    probs = model.predict_proba(X_te)[:, 1]

    best_t, cost_df = thresholds.cost_sensitive_threshold(
        probs,
        y_te.values,
        fp_cost=1.0,
        fn_cost=3.0,
        thresholds=np.linspace(0.1, 0.9, 17),
    )
    cost_df.to_csv(
        os.path.join(OUT_DIR, "cost_thresholds.csv"),
        index=False,
    )
    with open(os.path.join(OUT_DIR, "best_threshold.txt"), "w") as f:
        f.write(f"best_threshold={best_t:.3f}\n")


if __name__ == "__main__":
    main()
