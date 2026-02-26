"""End-to-end training and evaluation pipeline."""

from __future__ import annotations

import os
from typing import Dict, Tuple

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

from . import calibration, data, metrics, reporting


FEATURE_COLS = ["age", "priors_count", "juv_fel_count"]
LABEL_COL = "two_year_recid"
GROUP_COL = "race"


def train_model(
    df: pd.DataFrame,
) -> Tuple[LogisticRegression, pd.DataFrame, pd.DataFrame]:
    X = df[FEATURE_COLS]
    y = df[LABEL_COL]
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.3, random_state=7, stratify=y
    )
    model = LogisticRegression(max_iter=1000)
    model.fit(X_tr, y_tr)
    test_df = X_te.copy()
    test_df[LABEL_COL] = y_te.values
    test_df[GROUP_COL] = df.loc[X_te.index, GROUP_COL].values
    return model, test_df, X_te


def evaluate_model(
    model: LogisticRegression,
    test_df: pd.DataFrame,
    X_te: pd.DataFrame,
    threshold: float = 0.5,
) -> Dict[str, pd.DataFrame]:
    probs = model.predict_proba(X_te)[:, 1]
    preds = metrics.threshold_predictions(probs, threshold)
    test_df = test_df.copy()
    test_df["pred"] = preds

    group_df = metrics.group_metrics(
        test_df, LABEL_COL, "pred", GROUP_COL
    )
    overall = metrics.overall_metrics(
        test_df[LABEL_COL], test_df["pred"]
    )
    bins = np.linspace(0.0, 1.0, 6)
    ece = calibration.expected_calibration_error(
        probs, test_df[LABEL_COL], bins
    )
    risk_curve = metrics.risk_coverage_curve(
        probs, test_df[LABEL_COL].to_numpy()
    )
    return {
        "group_metrics": group_df,
        "overall_metrics": pd.DataFrame([overall]),
        "risk_curve": risk_curve,
        "ece": pd.DataFrame([{"ece": ece}]),
        "probs": pd.Series(probs, name="probs"),
        "preds": pd.Series(preds, name="preds"),
    }


def run_pipeline(
    data_path: str,
    out_dir: str,
    threshold: float = 0.5,
    make_plots: bool = True,
) -> None:
    os.makedirs(out_dir, exist_ok=True)
    df = data.load_compas_or_synth(data_path)
    model, test_df, X_te = train_model(df)
    results = evaluate_model(model, test_df, X_te, threshold)

    reporting.save_metrics_csv(
        results["group_metrics"],
        os.path.join(out_dir, "group_metrics.csv"),
    )
    reporting.save_metrics_csv(
        results["overall_metrics"],
        os.path.join(out_dir, "overall_metrics.csv"),
    )
    reporting.save_metrics_csv(
        results["risk_curve"],
        os.path.join(out_dir, "risk_coverage.csv"),
    )
    reporting.save_metrics_csv(
        results["ece"],
        os.path.join(out_dir, "ece_summary.csv"),
    )

    card = reporting.build_model_card(
        model_name="log_reg_baseline",
        overall_metrics=results["overall_metrics"].iloc[0].to_dict(),
        group_metrics=results["group_metrics"],
        data_summary={
            "rows": int(len(df)),
            "features": FEATURE_COLS,
            "label": LABEL_COL,
        },
        limitations=(
            "Synthetic data or single dataset evaluation. "
            "Not validated for deployment."
        ),
    )
    reporting.save_json(
        card, os.path.join(out_dir, "model_card.json")
    )

    if make_plots:
        try:
            from . import plots

            bins = np.linspace(0.0, 1.0, 6)
            calib_df = calibration.calibration_bins(
                results["probs"].to_numpy(),
                test_df[LABEL_COL].to_numpy(),
                bins,
            )
            plots.save_calibration_plot(
                calib_df,
                os.path.join(out_dir, "calibration_curve.png"),
            )
            plots.save_risk_coverage_plot(
                results["risk_curve"],
                os.path.join(out_dir, "risk_coverage_curve.png"),
            )
            plots.save_group_metric_bar(
                results["group_metrics"],
                "tpr",
                os.path.join(out_dir, "group_tpr.png"),
            )
        except ImportError:
            pass
