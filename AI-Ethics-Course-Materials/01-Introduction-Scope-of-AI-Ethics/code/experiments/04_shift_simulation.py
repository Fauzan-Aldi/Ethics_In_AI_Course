#!/usr/bin/env python3
"""Simulate a covariate shift and compute PSI."""

from __future__ import annotations

import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import data, shift
DATA_PATH = os.path.join(ROOT, "data", "compas-scores-two-years.csv")
OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    df = data.load_compas_or_synth(DATA_PATH)
    train_vals = df["priors_count"].to_numpy()
    deploy_vals = train_vals + np.random.normal(
        loc=0.5, scale=1.0, size=len(train_vals)
    )
    bins = np.linspace(
        min(train_vals), max(train_vals) + 1, 8
    )
    psi = shift.population_stability_index(
        train_vals, deploy_vals, bins
    )
    with open(os.path.join(OUT_DIR, "shift_summary.txt"), "w") as f:
        f.write(f"PSI={psi:.4f}\n")


if __name__ == "__main__":
    main()
