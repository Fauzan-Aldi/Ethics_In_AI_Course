"""Ranking and allocation utilities."""

from __future__ import annotations

from typing import Dict, Iterable, Tuple

import numpy as np


def top_k_indices(scores: np.ndarray, k: int) -> np.ndarray:
    if k <= 0:
        return np.array([], dtype=int)
    return np.argsort(scores)[::-1][:k]


def exposure_disparity(
    scores: np.ndarray,
    groups: Iterable[str],
    k: int,
) -> Tuple[float, float]:
    groups = np.asarray(list(groups))
    idx = top_k_indices(scores, k)
    top_groups = groups[idx]
    g0 = np.mean(top_groups == groups[0])
    g1 = np.mean(top_groups != groups[0])
    return float(g0), float(g1)


def precision_at_k(
    scores: np.ndarray,
    labels: np.ndarray,
    k: int,
) -> float:
    idx = top_k_indices(scores, k)
    if len(idx) == 0:
        return float("nan")
    return float(np.mean(labels[idx]))


def recall_at_k(
    scores: np.ndarray,
    labels: np.ndarray,
    k: int,
) -> float:
    idx = top_k_indices(scores, k)
    positives = labels.sum()
    if positives == 0:
        return float("nan")
    return float(labels[idx].sum() / positives)


def ndcg_at_k(
    scores: np.ndarray,
    labels: np.ndarray,
    k: int,
) -> float:
    idx = top_k_indices(scores, k)
    if len(idx) == 0:
        return float("nan")
    gains = (2.0 ** labels[idx] - 1.0) / np.log2(
        np.arange(2, len(idx) + 2)
    )
    dcg = gains.sum()
    ideal_idx = top_k_indices(labels, k)
    ideal_gains = (2.0 ** labels[ideal_idx] - 1.0) / np.log2(
        np.arange(2, len(ideal_idx) + 2)
    )
    idcg = ideal_gains.sum()
    if idcg == 0:
        return float("nan")
    return float(dcg / idcg)


def exposure_by_group(
    scores: np.ndarray,
    groups: Iterable[str],
    k: int,
    discount: np.ndarray | None = None,
) -> Dict[str, float]:
    idx = top_k_indices(scores, k)
    if len(idx) == 0:
        return {}
    if discount is None:
        discount = 1.0 / np.log2(np.arange(2, len(idx) + 2))
    top_groups = np.asarray(list(groups))[idx]
    exposure = {}
    for g in np.unique(top_groups):
        exposure[g] = float(discount[top_groups == g].sum())
    return exposure
