#!/usr/bin/env python3
"""Run interpretability analyses: coefficients and permutation importance."""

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

from src import data, interpretability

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

    coef_df = interpretability.linear_coefficients(
        model, X.columns
    )
    coef_df.to_csv(
        os.path.join(OUT_DIR, "coefficients.csv"), index=False
    )

    perm_df = interpretability.permutation_importance(
        model, X_te, y_te, metric="accuracy", n_repeats=10
    )
    perm_df.to_csv(
        os.path.join(OUT_DIR, "permutation_importance.csv"),
        index=False,
    )

    grid = np.linspace(X_te["age"].min(), X_te["age"].max(), 10)
    pd_df = interpretability.partial_dependence(
        model, X_te, "age", grid
    )
    pd_df.to_csv(
        os.path.join(OUT_DIR, "partial_dependence_age.csv"),
        index=False,
    )


if __name__ == "__main__":
    main()
