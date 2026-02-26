"""Core metrics for human-AI evaluation."""

from __future__ import annotations

import math
from typing import Dict

import numpy as np


EPS = 1e-12


def _as_binary_array(values: np.ndarray | list[int] | list[float]) -> np.ndarray:
    arr = np.asarray(values)
    if arr.size == 0:
        raise ValueError("input array must be non-empty")
    return (arr > 0).astype(int)


def safe_divide(numerator: float, denominator: float) -> float:
    if abs(denominator) < EPS:
        return 0.0
    return float(numerator) / float(denominator)


def click_through_rate(clicks: int | float, impressions: int | float) -> float:
    return safe_divide(float(clicks), float(impressions))


def harm_rate(harm_events: int | float, exposures: int | float) -> float:
    return safe_divide(float(harm_events), float(exposures))


def prevalence(labels: np.ndarray | list[int]) -> float:
    y = _as_binary_array(labels)
    return float(np.mean(y))


def confusion_counts(
    labels: np.ndarray | list[int], predictions: np.ndarray | list[int]
) -> Dict[str, int]:
    y_true = _as_binary_array(labels)
    y_pred = _as_binary_array(predictions)
    if y_true.shape != y_pred.shape:
        raise ValueError("labels and predictions must have the same shape")

    tp = int(np.sum((y_true == 1) & (y_pred == 1)))
    tn = int(np.sum((y_true == 0) & (y_pred == 0)))
    fp = int(np.sum((y_true == 0) & (y_pred == 1)))
    fn = int(np.sum((y_true == 1) & (y_pred == 0)))
    return {"tp": tp, "tn": tn, "fp": fp, "fn": fn}


def binary_classification_metrics(
    labels: np.ndarray | list[int], predictions: np.ndarray | list[int], beta: float = 1.0
) -> Dict[str, float]:
    if beta <= 0:
        raise ValueError("beta must be positive")

    counts = confusion_counts(labels, predictions)
    tp = counts["tp"]
    tn = counts["tn"]
    fp = counts["fp"]
    fn = counts["fn"]
    total = tp + tn + fp + fn

    precision = safe_divide(tp, tp + fp)
    recall = safe_divide(tp, tp + fn)
    accuracy = safe_divide(tp + tn, total)
    fpr = safe_divide(fp, fp + tn)
    fnr = safe_divide(fn, fn + tp)

    beta2 = beta * beta
    fbeta = safe_divide((1 + beta2) * precision * recall, beta2 * precision + recall)

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "fpr": fpr,
        "fnr": fnr,
        "f_beta": fbeta,
        "support": float(total),
        "tp": float(tp),
        "tn": float(tn),
        "fp": float(fp),
        "fn": float(fn),
    }


def brier_score(labels: np.ndarray | list[int], probabilities: np.ndarray | list[float]) -> float:
    y_true = _as_binary_array(labels).astype(float)
    probs = np.asarray(probabilities, dtype=float)
    if y_true.shape != probs.shape:
        raise ValueError("labels and probabilities must have the same shape")
    probs = np.clip(probs, 0.0, 1.0)
    return float(np.mean((probs - y_true) ** 2))


def expected_calibration_error(
    labels: np.ndarray | list[int], probabilities: np.ndarray | list[float], n_bins: int = 10
) -> float:
    if n_bins < 2:
        raise ValueError("n_bins must be at least 2")

    y_true = _as_binary_array(labels).astype(float)
    probs = np.asarray(probabilities, dtype=float)
    if y_true.shape != probs.shape:
        raise ValueError("labels and probabilities must have the same shape")

    probs = np.clip(probs, 0.0, 1.0)
    bin_edges = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0

    # digitize returns 1..n_bins; we shift to 0..n_bins-1
    bin_ids = np.digitize(probs, bin_edges[1:-1], right=False)

    for b in range(n_bins):
        mask = bin_ids == b
        if not np.any(mask):
            continue
        bin_conf = float(np.mean(probs[mask]))
        bin_acc = float(np.mean(y_true[mask]))
        weight = float(np.mean(mask))
        ece += weight * abs(bin_acc - bin_conf)

    return float(ece)


def calibration_hoeffding_bound(n_samples: int, delta: float = 0.05) -> float:
    if n_samples <= 0:
        raise ValueError("n_samples must be positive")
    if not 0 < delta < 1:
        raise ValueError("delta must be in (0, 1)")
    return math.sqrt(math.log(2.0 / delta) / (2.0 * n_samples))


def expected_cost(
    labels: np.ndarray | list[int],
    probabilities: np.ndarray | list[float],
    threshold: float,
    cost_fp: float,
    cost_fn: float,
) -> float:
    y_true = _as_binary_array(labels)
    probs = np.asarray(probabilities, dtype=float)
    if y_true.shape != probs.shape:
        raise ValueError("labels and probabilities must have the same shape")
    if cost_fp < 0 or cost_fn < 0:
        raise ValueError("costs must be non-negative")

    y_pred = (np.clip(probs, 0.0, 1.0) >= threshold).astype(int)
    counts = confusion_counts(y_true, y_pred)
    total = len(y_true)
    return safe_divide(cost_fp * counts["fp"] + cost_fn * counts["fn"], total)
