"""PAC-Bayes utilities for worked examples and report reproducibility."""

from __future__ import annotations

import math


EPS = 1e-12


def _clip01(value: float) -> float:
    return min(1.0 - EPS, max(EPS, float(value)))


def kl_bernoulli(q: float, p: float) -> float:
    q_c = _clip01(q)
    p_c = _clip01(p)
    return q_c * math.log(q_c / p_c) + (1.0 - q_c) * math.log((1.0 - q_c) / (1.0 - p_c))


def inverse_kl_upper(empirical_risk: float, complexity: float, max_iter: int = 80) -> float:
    if complexity < 0:
        raise ValueError("complexity must be non-negative")

    q = min(1.0 - EPS, max(0.0, float(empirical_risk)))
    if complexity == 0:
        return q

    lo, hi = q, 1.0 - EPS
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        if kl_bernoulli(q, mid) <= complexity:
            lo = mid
        else:
            hi = mid
    return float(lo)


def mcallester_bound(empirical_risk: float, kl_qp: float, n_samples: int, delta: float = 0.05) -> float:
    if n_samples <= 1:
        raise ValueError("n_samples must be > 1")
    if kl_qp < 0:
        raise ValueError("kl_qp must be non-negative")
    if not 0 < delta < 1:
        raise ValueError("delta must be in (0, 1)")

    term = (kl_qp + math.log((2.0 * math.sqrt(n_samples)) / delta)) / (2.0 * (n_samples - 1.0))
    return float(min(1.0, max(0.0, empirical_risk + math.sqrt(max(0.0, term)))))


def seeger_bound(empirical_risk: float, kl_qp: float, n_samples: int, delta: float = 0.05) -> float:
    if n_samples <= 0:
        raise ValueError("n_samples must be positive")
    if kl_qp < 0:
        raise ValueError("kl_qp must be non-negative")
    if not 0 < delta < 1:
        raise ValueError("delta must be in (0, 1)")

    complexity = (kl_qp + math.log((2.0 * math.sqrt(n_samples)) / delta)) / float(n_samples)
    return inverse_kl_upper(empirical_risk, complexity)


def pac_bayes_summary(empirical_risk: float, kl_qp: float, n_samples: int, delta: float = 0.05) -> dict:
    return {
        "empirical_risk": float(empirical_risk),
        "kl_qp": float(kl_qp),
        "n_samples": int(n_samples),
        "delta": float(delta),
        "mcallester_bound": mcallester_bound(empirical_risk, kl_qp, n_samples, delta),
        "seeger_bound": seeger_bound(empirical_risk, kl_qp, n_samples, delta),
    }
