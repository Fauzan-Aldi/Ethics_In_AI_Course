from __future__ import annotations

from typing import Dict, Iterable, Tuple

import numpy as np

try:
    from scipy.stats import ks_2samp
except Exception:  # pragma: no cover
    ks_2samp = None


def brier_score(y_true: Iterable[int], y_prob: Iterable[float]) -> float:
    y_true = np.asarray(y_true, dtype=float)
    y_prob = np.asarray(y_prob, dtype=float)
    return float(np.mean((y_prob - y_true) ** 2))


def expected_calibration_error(
    y_true: Iterable[int],
    y_prob: Iterable[float],
    n_bins: int = 10,
) -> float:
    y_true = np.asarray(y_true, dtype=float)
    y_prob = np.asarray(y_prob, dtype=float)
    bins = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    for i in range(n_bins):
        mask = (y_prob >= bins[i]) & (y_prob < bins[i + 1])
        if not np.any(mask):
            continue
        acc = np.mean(y_true[mask])
        conf = np.mean(y_prob[mask])
        ece += np.abs(acc - conf) * np.mean(mask)
    return float(ece)


def population_stability_index(
    ref: Iterable[float],
    cur: Iterable[float],
    bins: int = 10,
    eps: float = 1e-6,
) -> float:
    ref = np.asarray(ref, dtype=float)
    cur = np.asarray(cur, dtype=float)
    quantiles = np.linspace(0.0, 1.0, bins + 1)
    edges = np.quantile(ref, quantiles)
    edges[0] = -np.inf
    edges[-1] = np.inf

    ref_hist, _ = np.histogram(ref, bins=edges)
    cur_hist, _ = np.histogram(cur, bins=edges)

    ref_dist = ref_hist / max(1, ref_hist.sum())
    cur_dist = cur_hist / max(1, cur_hist.sum())

    ref_dist = np.clip(ref_dist, eps, 1.0)
    cur_dist = np.clip(cur_dist, eps, 1.0)

    psi = np.sum((cur_dist - ref_dist) * np.log(cur_dist / ref_dist))
    return float(psi)


def ks_statistic(ref: Iterable[float], cur: Iterable[float]) -> float:
    ref = np.asarray(ref, dtype=float)
    cur = np.asarray(cur, dtype=float)
    if ks_2samp is None:
        data = np.concatenate([ref, cur])
        data.sort()
        cdf_ref = np.searchsorted(np.sort(ref), data, side="right") / max(1, len(ref))
        cdf_cur = np.searchsorted(np.sort(cur), data, side="right") / max(1, len(cur))
        return float(np.max(np.abs(cdf_ref - cdf_cur)))
    return float(ks_2samp(ref, cur).statistic)


def _confusion_counts(y_true: np.ndarray, y_pred: np.ndarray) -> Tuple[int, int, int, int]:
    tp = int(np.sum((y_true == 1) & (y_pred == 1)))
    fp = int(np.sum((y_true == 0) & (y_pred == 1)))
    tn = int(np.sum((y_true == 0) & (y_pred == 0)))
    fn = int(np.sum((y_true == 1) & (y_pred == 0)))
    return tp, fp, tn, fn


def group_rates(
    y_true: Iterable[int],
    y_score: Iterable[float],
    groups: Iterable,
    threshold: float = 0.5,
) -> Dict[str, Dict[str, float]]:
    y_true = np.asarray(y_true, dtype=int)
    y_score = np.asarray(y_score, dtype=float)
    groups = np.asarray(groups)
    y_pred = (y_score >= threshold).astype(int)

    out: Dict[str, Dict[str, float]] = {}
    for g in np.unique(groups):
        mask = groups == g
        if not np.any(mask):
            continue
        tp, fp, tn, fn = _confusion_counts(y_true[mask], y_pred[mask])
        tpr = tp / max(1, (tp + fn))
        fpr = fp / max(1, (fp + tn))
        precision = tp / max(1, (tp + fp))
        base_rate = np.mean(y_true[mask])
        out[str(g)] = {
            "count": int(np.sum(mask)),
            "tpr": float(tpr),
            "fpr": float(fpr),
            "precision": float(precision),
            "base_rate": float(base_rate),
        }
    return out
