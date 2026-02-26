#!/usr/bin/env python3
"""Compute label quality and inter-annotator agreement metrics."""

from __future__ import annotations

import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import labeling

OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    rng = np.random.default_rng(7)
    n_items = 200
    base = rng.binomial(1, 0.3, size=n_items)
    labels_a = base.copy()
    labels_b = base.copy()
    flip_a = rng.random(n_items) < 0.05
    flip_b = rng.random(n_items) < 0.1
    labels_a[flip_a] = 1 - labels_a[flip_a]
    labels_b[flip_b] = 1 - labels_b[flip_b]

    agreement = labeling.agreement_rate(labels_a, labels_b)
    kappa = labeling.cohen_kappa(labels_a, labels_b)

    df, overall = labeling.adjudication_summary(
        np.vstack([labels_a, labels_b]).T
    )
    df.to_csv(
        os.path.join(OUT_DIR, "label_adjudication.csv"), index=False
    )
    with open(os.path.join(OUT_DIR, "label_quality.txt"), "w") as f:
        f.write(f"agreement={agreement:.3f}\n")
        f.write(f"kappa={kappa:.3f}\n")
        f.write(f"overall_item_agreement={overall:.3f}\n")


if __name__ == "__main__":
    main()
