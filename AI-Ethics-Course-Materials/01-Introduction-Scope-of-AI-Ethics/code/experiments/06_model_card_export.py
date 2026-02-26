#!/usr/bin/env python3
"""Export a lightweight model card."""

from __future__ import annotations

import os
import sys

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import data, metrics, reporting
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
    report_df = (
        X_te.assign(y_true=y_te.values, pred=preds, group=g_te.values)
    )
    group_metrics = metrics.group_metrics(
        report_df, "y_true", "pred", "group"
    )
    overall = metrics.overall_metrics(y_te.values, preds)

    card = reporting.build_model_card(
        model_name="log_reg_baseline",
        overall_metrics=overall,
        group_metrics=group_metrics,
        data_summary={
            "rows": len(df),
            "features": ["age", "priors_count", "juv_fel_count"],
            "label": "two_year_recid",
        },
        limitations="Single dataset evaluation only.",
    )
    reporting.save_json(
        card, os.path.join(OUT_DIR, "model_card.json")
    )


if __name__ == "__main__":
    main()
