#!/usr/bin/env python3
"""Simulate human-in-the-loop metrics."""

from __future__ import annotations

import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import human_factors

OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    rng = np.random.default_rng(7)
    n = 500
    model_decisions = rng.binomial(1, 0.4, size=n)
    human_decisions = model_decisions.copy()
    override = rng.random(n) < 0.12
    human_decisions[override] = 1 - human_decisions[override]
    times = rng.gamma(shape=2.0, scale=8.0, size=n)

    dashboard = human_factors.human_factors_dashboard(
        model_decisions, human_decisions, times
    )
    dashboard.to_csv(
        os.path.join(OUT_DIR, "human_factors_dashboard.csv"),
        index=False,
    )


if __name__ == "__main__":
    main()
