"""Fairness diagnostics for binary human-AI decisions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

import numpy as np

from .metrics import expected_calibration_error, safe_divide


@dataclass
class GroupFairnessMetrics:
    group: str
    support: int
    prevalence: float
    selection_rate: float
    precision: float
    recall: float
    fpr: float
    fnr: float

    def as_dict(self) -> dict:
        return {
            "group": self.group,
            "support": self.support,
            "prevalence": self.prevalence,
            "selection_rate": self.selection_rate,
            "precision": self.precision,
            "recall": self.recall,
            "fpr": self.fpr,
            "fnr": self.fnr,
        }


def _prepare(
    labels: np.ndarray | list[int], predictions: np.ndarray | list[int], groups: np.ndarray | list[str]
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    y_true = (np.asarray(labels) > 0).astype(int)
    y_pred = (np.asarray(predictions) > 0).astype(int)
    g = np.asarray(groups).astype(str)

    if y_true.shape != y_pred.shape or y_true.shape != g.shape:
        raise ValueError("labels, predictions, and groups must have the same shape")
    if y_true.size == 0:
        raise ValueError("inputs must be non-empty")

    return y_true, y_pred, g


def _group_rates(y_true: np.ndarray, y_pred: np.ndarray) -> tuple[float, float, float, float, float]:
    tp = int(np.sum((y_true == 1) & (y_pred == 1)))
    tn = int(np.sum((y_true == 0) & (y_pred == 0)))
    fp = int(np.sum((y_true == 0) & (y_pred == 1)))
    fn = int(np.sum((y_true == 1) & (y_pred == 0)))

    precision = safe_divide(tp, tp + fp)
    recall = safe_divide(tp, tp + fn)
    fpr = safe_divide(fp, fp + tn)
    fnr = safe_divide(fn, fn + tp)
    selection_rate = float(np.mean(y_pred))

    return precision, recall, fpr, fnr, selection_rate


def subgroup_metrics(
    labels: np.ndarray | list[int], predictions: np.ndarray | list[int], groups: np.ndarray | list[str]
) -> List[GroupFairnessMetrics]:
    y_true, y_pred, g = _prepare(labels, predictions, groups)
    results: list[GroupFairnessMetrics] = []

    for group in sorted(set(g.tolist())):
        mask = g == group
        gy = y_true[mask]
        gp = y_pred[mask]
        precision, recall, fpr, fnr, selection_rate = _group_rates(gy, gp)
        results.append(
            GroupFairnessMetrics(
                group=group,
                support=int(mask.sum()),
                prevalence=float(np.mean(gy)),
                selection_rate=selection_rate,
                precision=precision,
                recall=recall,
                fpr=fpr,
                fnr=fnr,
            )
        )

    return results


def demographic_parity_gap(
    labels: np.ndarray | list[int], predictions: np.ndarray | list[int], groups: np.ndarray | list[str]
) -> float:
    metrics = subgroup_metrics(labels, predictions, groups)
    rates = [m.selection_rate for m in metrics]
    return float(max(rates) - min(rates)) if rates else 0.0


def equalized_odds_gaps(
    labels: np.ndarray | list[int], predictions: np.ndarray | list[int], groups: np.ndarray | list[str]
) -> Dict[str, float]:
    metrics = subgroup_metrics(labels, predictions, groups)
    tprs = [m.recall for m in metrics]
    fprs = [m.fpr for m in metrics]

    tpr_gap = float(max(tprs) - min(tprs)) if tprs else 0.0
    fpr_gap = float(max(fprs) - min(fprs)) if fprs else 0.0
    return {
        "tpr_gap": tpr_gap,
        "fpr_gap": fpr_gap,
        "equalized_odds_max_gap": max(tpr_gap, fpr_gap),
    }


def predictive_parity_gap(
    labels: np.ndarray | list[int], predictions: np.ndarray | list[int], groups: np.ndarray | list[str]
) -> float:
    metrics = subgroup_metrics(labels, predictions, groups)
    precisions = [m.precision for m in metrics]
    return float(max(precisions) - min(precisions)) if precisions else 0.0


def group_calibration_ece(
    labels: np.ndarray | list[int],
    probabilities: np.ndarray | list[float],
    groups: np.ndarray | list[str],
    n_bins: int = 10,
) -> Dict[str, float]:
    y_true = (np.asarray(labels) > 0).astype(int)
    probs = np.clip(np.asarray(probabilities, dtype=float), 0.0, 1.0)
    g = np.asarray(groups).astype(str)

    if y_true.shape != probs.shape or y_true.shape != g.shape:
        raise ValueError("labels, probabilities, and groups must have the same shape")

    result: dict[str, float] = {}
    for group in sorted(set(g.tolist())):
        mask = g == group
        result[group] = expected_calibration_error(y_true[mask], probs[mask], n_bins=n_bins)

    if result:
        values = list(result.values())
        result["ece_gap"] = float(max(values) - min(values))
    else:
        result["ece_gap"] = 0.0

    return result


def fairness_summary(
    labels: np.ndarray | list[int],
    predictions: np.ndarray | list[int],
    probabilities: np.ndarray | list[float],
    groups: np.ndarray | list[str],
) -> Dict[str, float]:
    eq = equalized_odds_gaps(labels, predictions, groups)
    dp = demographic_parity_gap(labels, predictions, groups)
    pp = predictive_parity_gap(labels, predictions, groups)
    ece_by_group = group_calibration_ece(labels, probabilities, groups, n_bins=8)

    return {
        "demographic_parity_gap": dp,
        "predictive_parity_gap": pp,
        "tpr_gap": eq["tpr_gap"],
        "fpr_gap": eq["fpr_gap"],
        "equalized_odds_max_gap": eq["equalized_odds_max_gap"],
        "group_ece_gap": float(ece_by_group.get("ece_gap", 0.0)),
    }


def bootstrap_gap_ci(
    labels: np.ndarray | list[int],
    predictions: np.ndarray | list[int],
    probabilities: np.ndarray | list[float],
    groups: np.ndarray | list[str],
    metric: str = "equalized_odds_max_gap",
    n_bootstrap: int = 400,
    alpha: float = 0.05,
    seed: int = 7,
) -> Dict[str, float]:
    if n_bootstrap <= 10:
        raise ValueError("n_bootstrap must be > 10")
    if not 0 < alpha < 1:
        raise ValueError("alpha must be in (0, 1)")

    y_true = (np.asarray(labels) > 0).astype(int)
    y_pred = (np.asarray(predictions) > 0).astype(int)
    probs = np.clip(np.asarray(probabilities, dtype=float), 0.0, 1.0)
    g = np.asarray(groups).astype(str)

    if not (y_true.shape == y_pred.shape == probs.shape == g.shape):
        raise ValueError("labels, predictions, probabilities, and groups must share shape")

    rng = np.random.default_rng(seed)
    n = y_true.shape[0]
    estimates: list[float] = []

    for _ in range(n_bootstrap):
        idx = rng.integers(0, n, size=n)
        summary = fairness_summary(y_true[idx], y_pred[idx], probs[idx], g[idx])
        estimates.append(float(summary[metric]))

    sorted_est = np.sort(np.asarray(estimates, dtype=float))
    lo_idx = int((alpha / 2.0) * (len(sorted_est) - 1))
    hi_idx = int((1.0 - alpha / 2.0) * (len(sorted_est) - 1))

    return {
        "metric": metric,
        "mean": float(np.mean(sorted_est)),
        "ci_lower": float(sorted_est[lo_idx]),
        "ci_upper": float(sorted_est[hi_idx]),
        "n_bootstrap": float(n_bootstrap),
    }
