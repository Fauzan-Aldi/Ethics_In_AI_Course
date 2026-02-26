"""Data loading and synthetic data generation helpers."""

from __future__ import annotations

import os
from typing import Iterable, Optional

import numpy as np
import pandas as pd


EXPECTED_COLUMNS = [
    "age",
    "priors_count",
    "juv_fel_count",
    "two_year_recid",
    "race",
]


def _ensure_columns(df: pd.DataFrame, required: Iterable[str]) -> None:
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(
            "Missing required columns: " + ", ".join(missing)
        )


def load_compas_or_synth(
    path: Optional[str],
    seed: int = 7,
    n_rows: int = 2000,
) -> pd.DataFrame:
    """
    Load COMPAS-style data if available, otherwise return a synthetic dataset.

    The synthetic dataset is designed for pedagogy: it contains correlated
    features and group-dependent base rates to reproduce fairness trade-offs.
    """
    if path and os.path.exists(path):
        df = pd.read_csv(path)
        _ensure_columns(df, EXPECTED_COLUMNS)
        return df

    rng = np.random.default_rng(seed)
    race = rng.choice(
        ["African-American", "Caucasian"],
        size=n_rows,
        p=[0.45, 0.55],
    )
    age = rng.integers(18, 70, size=n_rows)
    priors = rng.poisson(lam=2.5, size=n_rows)
    juv = rng.poisson(lam=0.3, size=n_rows)

    base = np.where(race == "African-American", 0.30, 0.18)
    logit = (
        -2.0
        + 0.06 * (priors - 2)
        + 0.08 * juv
        + 0.02 * (30 - age)
        + base
    )
    probs = 1.0 / (1.0 + np.exp(-logit))
    labels = rng.binomial(1, probs, size=n_rows)

    return pd.DataFrame(
        {
            "age": age,
            "priors_count": priors,
            "juv_fel_count": juv,
            "two_year_recid": labels,
            "race": race,
        }
    )
