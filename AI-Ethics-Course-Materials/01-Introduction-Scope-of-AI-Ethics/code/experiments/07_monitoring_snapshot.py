#!/usr/bin/env python3
"""Create a simple monitoring snapshot for dashboarding."""

from __future__ import annotations

import os
import sys

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import data, metrics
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
    preds = metrics.threshold_predictions(probs, threshold=0.5)
    overall = metrics.overall_metrics(y_te.values, preds)
    avg_score = float(np.mean(probs))
    snapshot = {
        "accuracy": overall["accuracy"],
        "tpr": overall["tpr"],
        "fpr": overall["fpr"],
        "avg_score": avg_score,
        "n_samples": int(len(y_te)),
    }

    path = os.path.join(OUT_DIR, "monitoring_snapshot.csv")
    with open(path, "w") as f:
        f.write("metric,value\n")
        for key, val in snapshot.items():
            f.write(f"{key},{val}\n")


if __name__ == "__main__":
    main()
