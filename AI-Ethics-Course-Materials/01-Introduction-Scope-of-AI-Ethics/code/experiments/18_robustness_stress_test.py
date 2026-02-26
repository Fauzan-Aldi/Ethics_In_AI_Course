#!/usr/bin/env python3
"""Stress test performance under noise and label flips."""

from __future__ import annotations

import os
import sys

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import data, robustness

DATA_PATH = os.path.join(ROOT, "data", "compas-scores-two-years.csv")
OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    df = data.load_compas_or_synth(DATA_PATH)
    X = df[["age", "priors_count", "juv_fel_count"]]
    y = df["two_year_recid"].to_numpy()
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.3, random_state=7, stratify=y
    )
    model = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)

    noise_df = robustness.evaluate_noise_robustness(
        model, X_te, y_te, noise_levels=[0.0, 0.2, 0.5, 1.0]
    )
    noise_df.to_csv(
        os.path.join(OUT_DIR, "robustness_noise.csv"), index=False
    )

    y_flip = robustness.flip_labels(y_te, rate=0.1)
    noisy_scores = model.predict_proba(X_te)[:, 1]
    acc_flip = float(((noisy_scores >= 0.5).astype(int) == y_flip).mean())
    with open(os.path.join(OUT_DIR, "label_noise.txt"), "w") as f:
        f.write(f"accuracy_label_noise_0.1={acc_flip:.4f}\n")


if __name__ == "__main__":
    main()
