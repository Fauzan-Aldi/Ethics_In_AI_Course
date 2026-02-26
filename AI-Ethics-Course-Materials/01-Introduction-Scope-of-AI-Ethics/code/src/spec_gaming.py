"""Specification gaming simulations."""

from __future__ import annotations

from typing import Dict, Tuple

import numpy as np
import pandas as pd


def simulate_proxy_optimization(
    n: int = 1000,
    correlation: float = 0.6,
    budget: int = 100,
    seed: int = 7,
) -> Tuple[pd.DataFrame, Dict[str, float]]:
    rng = np.random.default_rng(seed)
    true_util = rng.normal(0.0, 1.0, size=n)
    noise = rng.normal(0.0, 1.0, size=n)
    proxy = correlation * true_util + (1 - correlation) * noise

    df = pd.DataFrame({"true_utility": true_util, "proxy": proxy})
    top_proxy = df.sort_values("proxy", ascending=False).head(budget)
    top_true = df.sort_values("true_utility", ascending=False).head(budget)

    proxy_mean = float(top_proxy["true_utility"].mean())
    optimal_mean = float(top_true["true_utility"].mean())
    gap = optimal_mean - proxy_mean

    summary = {
        "proxy_topk_true_mean": proxy_mean,
        "optimal_topk_true_mean": optimal_mean,
        "gaming_gap": gap,
    }
    return df, summary
