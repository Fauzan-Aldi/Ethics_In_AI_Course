from __future__ import annotations

from typing import Dict

import numpy as np
import pandas as pd
from sklearn.metrics import (
    average_precision_score,
    brier_score_loss,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)


def expected_calibration_error(y_true: np.ndarray, proba: np.ndarray, n_bins: int = 10) -> float:
    bins = np.linspace(0.0, 1.0, n_bins + 1)
    ids = np.digitize(proba, bins) - 1
    ece = 0.0
    n = len(y_true)
    for b in range(n_bins):
        mask = ids == b
        if np.any(mask):
            acc = y_true[mask].mean()
            conf = proba[mask].mean()
            ece += (mask.sum() / n) * abs(acc - conf)
    return float(ece)


def classification_metrics(y_true: np.ndarray, proba: np.ndarray, y_pred: np.ndarray) -> Dict[str, float]:
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
    out = {
        "auroc": float(roc_auc_score(y_true, proba)),
        "average_precision": float(average_precision_score(y_true, proba)),
        "brier": float(brier_score_loss(y_true, proba)),
        "ece": expected_calibration_error(y_true, proba, n_bins=12),
        "precision": float(precision_score(y_true, y_pred, zero_division=0)),
        "recall": float(recall_score(y_true, y_pred, zero_division=0)),
        "f1": float(f1_score(y_true, y_pred, zero_division=0)),
        "tp": int(tp),
        "fp": int(fp),
        "tn": int(tn),
        "fn": int(fn),
    }
    return out


def subgroup_outcomes(df: pd.DataFrame, label_col: str, pred_col: str, proba_col: str, group_col: str) -> pd.DataFrame:
    rows = []
    for group_value, chunk in df.groupby(group_col):
        y = chunk[label_col].to_numpy()
        p = chunk[proba_col].to_numpy()
        yhat = chunk[pred_col].to_numpy()
        tn, fp, fn, tp = confusion_matrix(y, yhat, labels=[0, 1]).ravel()
        tpr = tp / (tp + fn + 1e-12)
        fpr = fp / (fp + tn + 1e-12)
        sr = yhat.mean()
        rows.append(
            {
                "group": group_col,
                "value": str(group_value),
                "n": int(len(chunk)),
                "selection_rate": float(sr),
                "tpr": float(tpr),
                "fpr": float(fpr),
                "positive_rate": float(y.mean()),
                "avg_score": float(p.mean()),
            }
        )
    return pd.DataFrame(rows)
