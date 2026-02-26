#!/usr/bin/env python3
"""Analyze calibration and temperature scaling."""

from __future__ import annotations

import os
import sys

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import calibration, data, plots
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

    bins = np.linspace(0.0, 1.0, 6)
    before = calibration.expected_calibration_error(
        probs, y_te.values, bins
    )
    temp, scaled = calibration.temperature_scale(
        probs, y_te.values
    )
    after = calibration.expected_calibration_error(
        scaled, y_te.values, bins
    )

    with open(os.path.join(OUT_DIR, "calibration_summary.txt"), "w") as f:
        f.write(f"ECE_before={before:.4f}\n")
        f.write(f"Temperature={temp:.3f}\n")
        f.write(f"ECE_after={after:.4f}\n")

    df_bins = calibration.calibration_bins(probs, y_te.values, bins)
    plots.save_calibration_plot(
        df_bins, os.path.join(OUT_DIR, "calibration_curve.png")
    )


if __name__ == "__main__":
    main()
