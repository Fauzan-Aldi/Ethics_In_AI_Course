from __future__ import annotations

from typing import Tuple

import numpy as np
import pandas as pd
from scipy.stats import ks_2samp

from .config import NUMERIC_FEATURES


def _safe_hist(values: np.ndarray, bins: np.ndarray) -> np.ndarray:
    hist, _ = np.histogram(values, bins=bins)
    hist = hist.astype(float) + 1e-8
    return hist / hist.sum()


def population_stability_index(reference: np.ndarray, current: np.ndarray, bins: int = 10) -> float:
    lo = min(np.nanmin(reference), np.nanmin(current))
    hi = max(np.nanmax(reference), np.nanmax(current))
    edges = np.linspace(lo, hi, bins + 1)
    ref = _safe_hist(reference, edges)
    cur = _safe_hist(current, edges)
    return float(np.sum((cur - ref) * np.log(cur / ref)))


def drift_stats(reference: np.ndarray, current: np.ndarray) -> Tuple[float, float]:
    ks = float(ks_2samp(reference, current).statistic)
    psi = population_stability_index(reference, current, bins=10)
    return ks, psi


def monitoring_snapshot(
    reference_df: pd.DataFrame,
    current_df: pd.DataFrame,
    ks_threshold: float,
    psi_threshold: float,
) -> pd.DataFrame:
    rows = []
    for col in NUMERIC_FEATURES:
        ks, psi = drift_stats(reference_df[col].to_numpy(), current_df[col].to_numpy())
        status = "alert" if (ks > ks_threshold or psi > psi_threshold) else "normal"
        rows.append({"feature": col, "ks": ks, "psi": psi, "status": status})
    return pd.DataFrame(rows)
