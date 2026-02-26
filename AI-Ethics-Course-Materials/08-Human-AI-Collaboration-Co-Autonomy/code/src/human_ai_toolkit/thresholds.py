"""Threshold selection helpers, including Neyman-Pearson constraints."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List

import numpy as np

from .metrics import binary_classification_metrics


@dataclass
class ThresholdResult:
    threshold: float
    accuracy: float
    precision: float
    recall: float
    fpr: float
    fnr: float
    f1: float
    support: int

    def as_dict(self) -> dict:
        return {
            "threshold": self.threshold,
            "accuracy": self.accuracy,
            "precision": self.precision,
            "recall": self.recall,
            "fpr": self.fpr,
            "fnr": self.fnr,
            "f1": self.f1,
            "support": self.support,
        }


def _prepare_inputs(scores: np.ndarray | list[float], labels: np.ndarray | list[int]) -> tuple[np.ndarray, np.ndarray]:
    s = np.asarray(scores, dtype=float)
    y = (np.asarray(labels) > 0).astype(int)
    if s.shape != y.shape:
        raise ValueError("scores and labels must have the same shape")
    s = np.clip(s, 0.0, 1.0)
    return s, y


def threshold_predictions(scores: np.ndarray | list[float], threshold: float) -> np.ndarray:
    s = np.clip(np.asarray(scores, dtype=float), 0.0, 1.0)
    return (s >= float(threshold)).astype(int)


def threshold_metrics(
    scores: np.ndarray | list[float], labels: np.ndarray | list[int], threshold: float
) -> ThresholdResult:
    s, y = _prepare_inputs(scores, labels)
    preds = threshold_predictions(s, threshold)
    metrics = binary_classification_metrics(y, preds)
    return ThresholdResult(
        threshold=float(threshold),
        accuracy=metrics["accuracy"],
        precision=metrics["precision"],
        recall=metrics["recall"],
        fpr=metrics["fpr"],
        fnr=metrics["fnr"],
        f1=metrics["f_beta"],
        support=int(metrics["support"]),
    )


def sweep_thresholds(
    scores: np.ndarray | list[float],
    labels: np.ndarray | list[int],
    thresholds: Iterable[float] | None = None,
) -> List[ThresholdResult]:
    s, y = _prepare_inputs(scores, labels)
    if thresholds is None:
        # include score-tied candidates and endpoints for exact turning points
        candidates = np.unique(np.concatenate(([0.0], s, [1.0])))
    else:
        candidates = np.asarray(list(thresholds), dtype=float)

    return [threshold_metrics(s, y, float(t)) for t in sorted(set(candidates.tolist()))]


def neyman_pearson_threshold(
    scores: np.ndarray | list[float], labels: np.ndarray | list[int], alpha: float = 0.1
) -> ThresholdResult:
    if not 0 <= alpha <= 1:
        raise ValueError("alpha must be in [0, 1]")

    results = sweep_thresholds(scores, labels)
    feasible = [r for r in results if r.fpr <= alpha + 1e-12]
    if not feasible:
        return threshold_metrics(scores, labels, 1.0)

    # Primary objective: maximize recall under FPR constraint.
    # Tie-breakers: higher F1, lower FPR, higher threshold.
    feasible.sort(key=lambda r: (r.recall, r.f1, -r.fpr, r.threshold), reverse=True)
    return feasible[0]


def cost_sensitive_threshold(cost_fp: float, cost_fn: float) -> float:
    if cost_fp < 0 or cost_fn < 0:
        raise ValueError("costs must be non-negative")
    if cost_fp == 0 and cost_fn == 0:
        return 0.5
    return float(cost_fp) / float(cost_fp + cost_fn)


def choose_threshold_by_objective(
    scores: np.ndarray | list[float],
    labels: np.ndarray | list[int],
    objective: str = "f1",
    max_fpr: float | None = None,
) -> ThresholdResult:
    objective = objective.lower().strip()
    results = sweep_thresholds(scores, labels)

    if max_fpr is not None:
        if not 0 <= max_fpr <= 1:
            raise ValueError("max_fpr must be in [0, 1]")
        results = [r for r in results if r.fpr <= max_fpr + 1e-12]
        if not results:
            return threshold_metrics(scores, labels, 1.0)

    if objective == "f1":
        key = lambda r: (r.f1, r.recall, -r.fpr)
    elif objective == "accuracy":
        key = lambda r: (r.accuracy, r.f1, -r.fpr)
    elif objective in {"youden", "youden_j"}:
        key = lambda r: (r.recall - r.fpr, r.f1)
    else:
        raise ValueError(f"unsupported objective: {objective}")

    return max(results, key=key)
