"""Statistical utilities for evaluation."""

from __future__ import annotations

from typing import Callable, Iterable, Tuple

import numpy as np

try:
    from scipy.stats import norm
except ImportError:  # pragma: no cover - optional dependency
    norm = None


def bootstrap_ci(
    values: Iterable[float],
    statistic: Callable[[np.ndarray], float],
    n_boot: int = 1000,
    alpha: float = 0.05,
    seed: int = 7,
) -> Tuple[float, float]:
    rng = np.random.default_rng(seed)
    values = np.asarray(list(values))
    stats = []
    for _ in range(n_boot):
        sample = rng.choice(values, size=len(values), replace=True)
        stats.append(statistic(sample))
    lower = np.quantile(stats, alpha / 2.0)
    upper = np.quantile(stats, 1.0 - alpha / 2.0)
    return float(lower), float(upper)


def bootstrap_difference_ci(
    values_a: Iterable[float],
    values_b: Iterable[float],
    statistic: Callable[[np.ndarray], float],
    n_boot: int = 1000,
    alpha: float = 0.05,
    seed: int = 7,
) -> Tuple[float, float]:
    rng = np.random.default_rng(seed)
    a = np.asarray(list(values_a))
    b = np.asarray(list(values_b))
    stats = []
    for _ in range(n_boot):
        sample_a = rng.choice(a, size=len(a), replace=True)
        sample_b = rng.choice(b, size=len(b), replace=True)
        stats.append(statistic(sample_a) - statistic(sample_b))
    lower = np.quantile(stats, alpha / 2.0)
    upper = np.quantile(stats, 1.0 - alpha / 2.0)
    return float(lower), float(upper)


def permutation_test(
    values_a: Iterable[float],
    values_b: Iterable[float],
    statistic: Callable[[np.ndarray], float],
    n_perm: int = 2000,
    seed: int = 7,
) -> Tuple[float, float]:
    rng = np.random.default_rng(seed)
    a = np.asarray(list(values_a))
    b = np.asarray(list(values_b))
    observed = float(statistic(a) - statistic(b))
    combined = np.concatenate([a, b])
    count = 0
    for _ in range(n_perm):
        rng.shuffle(combined)
        perm_a = combined[: len(a)]
        perm_b = combined[len(a) :]
        diff = statistic(perm_a) - statistic(perm_b)
        if abs(diff) >= abs(observed):
            count += 1
    p_value = (count + 1) / (n_perm + 1)
    return observed, float(p_value)


def cohen_d(values_a: Iterable[float], values_b: Iterable[float]) -> float:
    a = np.asarray(list(values_a))
    b = np.asarray(list(values_b))
    if len(a) == 0 or len(b) == 0:
        return float("nan")
    pooled = np.sqrt(
        ((a.std(ddof=1) ** 2) + (b.std(ddof=1) ** 2)) / 2.0
    )
    if pooled == 0:
        return float("nan")
    return float((a.mean() - b.mean()) / pooled)


def wilson_interval(
    successes: int,
    n: int,
    alpha: float = 0.05,
) -> Tuple[float, float]:
    if n <= 0:
        return float("nan"), float("nan")
    if norm is not None:
        z = float(norm.ppf(1.0 - alpha / 2.0))
    else:
        z = 1.96 if abs(alpha - 0.05) < 1e-6 else 1.96
    p = successes / n
    denom = 1.0 + (z**2) / n
    center = p + (z**2) / (2.0 * n)
    margin = z * np.sqrt((p * (1 - p) / n) + (z**2) / (4.0 * n**2))
    lower = (center - margin) / denom
    upper = (center + margin) / denom
    return float(lower), float(upper)
