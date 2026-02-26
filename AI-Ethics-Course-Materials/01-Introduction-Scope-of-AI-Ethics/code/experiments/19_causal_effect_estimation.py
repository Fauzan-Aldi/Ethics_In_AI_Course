#!/usr/bin/env python3
"""Estimate a simple treatment effect with propensity weighting."""

from __future__ import annotations

import os
import sys

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import causal, data

DATA_PATH = os.path.join(ROOT, "data", "compas-scores-two-years.csv")
OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    df = data.load_compas_or_synth(DATA_PATH)
    df["treatment"] = (df["priors_count"] > 2).astype(int)
    outcome = df["two_year_recid"].to_numpy()
    treatment = df["treatment"].to_numpy()
    covariates = df[["age", "juv_fel_count"]]

    diff = causal.difference_in_means(treatment, outcome)
    ate, prop = causal.propensity_score_ate(
        covariates, treatment, outcome
    )

    out = pd.DataFrame(
        [{"diff_in_means": diff, "ipw_ate": ate}]
    )
    out.to_csv(
        os.path.join(OUT_DIR, "causal_effects.csv"), index=False
    )
    pd.DataFrame({"propensity": prop}).to_csv(
        os.path.join(OUT_DIR, "propensity_scores.csv"), index=False
    )


if __name__ == "__main__":
    main()
