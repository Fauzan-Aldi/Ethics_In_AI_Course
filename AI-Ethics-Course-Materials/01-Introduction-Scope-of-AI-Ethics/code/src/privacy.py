"""Privacy utilities for basic audits and DP-style noise."""

from __future__ import annotations

from typing import Iterable, Tuple

import numpy as np
import pandas as pd


def k_anonymity(
    df: pd.DataFrame, quasi_identifiers: Iterable[str]
) -> Tuple[int, pd.DataFrame]:
    counts = (
        df.groupby(list(quasi_identifiers))
        .size()
        .reset_index(name="count")
    )
    k = int(counts["count"].min()) if not counts.empty else 0
    return k, counts


def l_diversity(
    df: pd.DataFrame,
    quasi_identifiers: Iterable[str],
    sensitive_col: str,
) -> Tuple[int, pd.DataFrame]:
    diversity = (
        df.groupby(list(quasi_identifiers))[sensitive_col]
        .nunique()
        .reset_index(name="l_diversity")
    )
    l_min = (
        int(diversity["l_diversity"].min()) if not diversity.empty else 0
    )
    return l_min, diversity


def add_laplace_noise(
    value: float,
    epsilon: float,
    seed: int = 7,
) -> float:
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    rng = np.random.default_rng(seed)
    scale = 1.0 / epsilon
    return float(value + rng.laplace(0.0, scale))


def dp_histogram(
    values: Iterable[float],
    bins: Iterable[float],
    epsilon: float,
    seed: int = 7,
) -> pd.DataFrame:
    counts, edges = np.histogram(values, bins=bins)
    rng = np.random.default_rng(seed)
    noisy = counts + rng.laplace(0.0, 1.0 / epsilon, size=len(counts))
    rows = []
    for i in range(len(counts)):
        rows.append(
            {
                "bin_start": float(edges[i]),
                "bin_end": float(edges[i + 1]),
                "count": int(counts[i]),
                "dp_count": float(noisy[i]),
            }
        )
    return pd.DataFrame(rows)
