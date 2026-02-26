from __future__ import annotations

from typing import Tuple

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from .config import PipelineConfig


def _sigmoid(x: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-x))


def generate_hiringassist_data(cfg: PipelineConfig) -> pd.DataFrame:
    """Generate a realistic synthetic hiring-screening dataset.

    The data intentionally contains group and feature interactions so that
    fairness/robustness analyses produce non-trivial findings.
    """
    rng = np.random.default_rng(cfg.seed)
    n = cfg.n_rows

    education = rng.choice(["hs", "bachelors", "masters", "phd"], n, p=[0.15, 0.45, 0.30, 0.10])
    job_family = rng.choice(["ops", "sales", "engineering", "research", "support"], n, p=[0.20, 0.20, 0.30, 0.15, 0.15])
    gender = rng.choice(["female", "male", "nonbinary"], n, p=[0.48, 0.49, 0.03])
    age_band = rng.choice(["18-29", "30-44", "45-60", "60+"], n, p=[0.32, 0.43, 0.20, 0.05])
    eth_group = rng.choice(["group_A", "group_B", "group_C", "group_D"], n, p=[0.35, 0.30, 0.10, 0.25])

    edu_boost = pd.Series(education).map({"hs": -0.4, "bachelors": 0.0, "masters": 0.25, "phd": 0.45}).to_numpy()
    family_boost = pd.Series(job_family).map(
        {"ops": -0.10, "sales": 0.05, "engineering": 0.20, "research": 0.24, "support": -0.05}
    ).to_numpy()

    years_exp = rng.normal(6.0 + 2.2 * (education == "masters") + 3.1 * (education == "phd"), 3.0, n)
    years_exp = np.clip(years_exp, 0.0, 22.0)

    test_score = rng.normal(70 + 6.5 * (job_family == "engineering") + 5.5 * (job_family == "research"), 12.0, n)
    test_score = np.clip(test_score, 25.0, 100.0)

    portfolio_score = rng.normal(62 + 5.5 * (job_family == "engineering") + 2.5 * (job_family == "research"), 15.0, n)
    portfolio_score = np.clip(portfolio_score, 0.0, 100.0)

    gap_base = rng.exponential(scale=6.0, size=n)
    gap_months = np.clip(gap_base + 2.0 * (age_band == "60+"), 0.0, 40.0)

    bias_gender = pd.Series(gender).map({"female": -0.08, "male": 0.0, "nonbinary": -0.12}).to_numpy()
    bias_eth = pd.Series(eth_group).map({"group_A": 0.0, "group_B": -0.04, "group_C": -0.12, "group_D": 0.02}).to_numpy()
    bias_age = pd.Series(age_band).map({"18-29": -0.02, "30-44": 0.02, "45-60": 0.00, "60+": -0.10}).to_numpy()

    latent = (
        -1.15
        + 0.10 * years_exp
        + 0.030 * test_score
        + 0.020 * portfolio_score
        - 0.055 * gap_months
        + edu_boost
        + family_boost
        + bias_gender
        + bias_eth
        + bias_age
        + rng.normal(0, 0.65, n)
    )

    proba = _sigmoid(latent)
    label = rng.binomial(1, proba)

    return pd.DataFrame(
        {
            "years_exp": years_exp,
            "test_score": test_score,
            "portfolio_score": portfolio_score,
            "gap_months": gap_months,
            "education": education,
            "job_family": job_family,
            "gender": gender,
            "age_band": age_band,
            "eth_group": eth_group,
            "label": label,
        }
    )


def split_dataset(
    df: pd.DataFrame,
    cfg: PipelineConfig,
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Split into train/validation/test using reproducible random state."""
    train_df, temp_df = train_test_split(
        df,
        test_size=(1.0 - cfg.train_ratio),
        random_state=cfg.seed,
        stratify=df["label"],
    )

    rel_test = cfg.test_ratio / (cfg.val_ratio + cfg.test_ratio)
    val_df, test_df = train_test_split(
        temp_df,
        test_size=rel_test,
        random_state=cfg.seed,
        stratify=temp_df["label"],
    )

    return train_df.reset_index(drop=True), val_df.reset_index(drop=True), test_df.reset_index(drop=True)
