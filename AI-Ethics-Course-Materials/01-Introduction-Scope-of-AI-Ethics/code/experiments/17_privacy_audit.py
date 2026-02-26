#!/usr/bin/env python3
"""Compute basic privacy metrics such as k-anonymity and l-diversity."""

from __future__ import annotations

import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import data, privacy

DATA_PATH = os.path.join(ROOT, "data", "compas-scores-two-years.csv")
OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    df = data.load_compas_or_synth(DATA_PATH)
    df["age_bucket"] = (df["age"] // 10) * 10

    k, k_counts = privacy.k_anonymity(
        df, ["age_bucket", "race"]
    )
    l_min, l_counts = privacy.l_diversity(
        df, ["age_bucket", "race"], "two_year_recid"
    )

    k_counts.to_csv(
        os.path.join(OUT_DIR, "k_anonymity_counts.csv"),
        index=False,
    )
    l_counts.to_csv(
        os.path.join(OUT_DIR, "l_diversity_counts.csv"),
        index=False,
    )
    with open(os.path.join(OUT_DIR, "privacy_summary.txt"), "w") as f:
        f.write(f"k_anonymity={k}\n")
        f.write(f"l_diversity_min={l_min}\n")

    bins = np.linspace(df["age"].min(), df["age"].max(), 8)
    dp_hist = privacy.dp_histogram(
        df["age"].to_numpy(), bins=bins, epsilon=1.0
    )
    dp_hist.to_csv(
        os.path.join(OUT_DIR, "dp_age_histogram.csv"),
        index=False,
    )


if __name__ == "__main__":
    main()
