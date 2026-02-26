#!/usr/bin/env python3
"""Compute subgroup calibration metrics and temperature scaling."""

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

from src import calibration, data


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

    bins = np.linspace(0.0, 1.0, 6)
    rows = []
    for group in np.unique(g_te):
        mask = g_te.values == group
        ece_before = calibration.expected_calibration_error(
            probs[mask], y_te.values[mask], bins
        )
        temp, scaled = calibration.temperature_scale(
            probs[mask], y_te.values[mask]
        )
        ece_after = calibration.expected_calibration_error(
            scaled, y_te.values[mask], bins
        )
        rows.append(
            {
                "group": group,
                "n": int(mask.sum()),
                "ece_before": float(ece_before),
                "temperature": float(temp),
                "ece_after": float(ece_after),
            }
        )

    out_df = pd.DataFrame(rows)
    out_df.to_csv(
        os.path.join(OUT_DIR, "subgroup_calibration.csv"),
        index=False,
    )


if __name__ == "__main__":
    main()
