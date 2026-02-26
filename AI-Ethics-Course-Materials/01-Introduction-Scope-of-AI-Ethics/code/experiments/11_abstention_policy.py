#!/usr/bin/env python3
"""Evaluate abstention policies with risk-coverage curves."""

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

from src import data


DATA_PATH = os.path.join(ROOT, "data", "compas-scores-two-years.csv")
OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def build_curve(probs: np.ndarray, y_true: np.ndarray) -> pd.DataFrame:
    thresholds = np.linspace(0.5, 0.95, 10)
    conf = np.maximum(probs, 1.0 - probs)
    rows = []
    for t in thresholds:
        keep = conf >= t
        if keep.sum() == 0:
            continue
        preds = (probs[keep] >= 0.5).astype(int)
        risk = float((preds != y_true[keep]).mean())
        coverage = float(keep.mean())
        rows.append({"threshold": t, "risk": risk, "coverage": coverage})
    return pd.DataFrame(rows)


def main() -> None:
    df = data.load_compas_or_synth(DATA_PATH)
    X = df[["age", "priors_count", "juv_fel_count"]]
    y = df["two_year_recid"].to_numpy()
    g = df["race"].to_numpy()
    X_tr, X_te, y_tr, y_te, g_te = train_test_split(
        X, y, g, test_size=0.3, random_state=7, stratify=y
    )
    model = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
    probs = model.predict_proba(X_te)[:, 1]

    overall = build_curve(probs, y_te)
    overall.to_csv(
        os.path.join(OUT_DIR, "risk_coverage_overall.csv"),
        index=False,
    )

    group_rows = []
    for group in np.unique(g_te):
        mask = g_te == group
        curve = build_curve(probs[mask], y_te[mask])
        curve["group"] = group
        group_rows.append(curve)
    pd.concat(group_rows, ignore_index=True).to_csv(
        os.path.join(OUT_DIR, "risk_coverage_by_group.csv"),
        index=False,
    )

    target_risk = 0.08
    feasible = overall[overall["risk"] <= target_risk]
    if not feasible.empty:
        chosen = feasible.loc[feasible["coverage"].idxmax()]
    else:
        chosen = overall.loc[overall["risk"].idxmin()]
    with open(
        os.path.join(OUT_DIR, "risk_coverage_policy.txt"), "w"
    ) as f:
        f.write(
            "target_risk="
            f"{target_risk:.3f},threshold={chosen['threshold']:.2f},"
            f"coverage={chosen['coverage']:.3f},risk={chosen['risk']:.3f}\n"
        )


if __name__ == "__main__":
    main()
