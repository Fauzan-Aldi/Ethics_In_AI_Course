#!/usr/bin/env python3
"""Simulate specification gaming via proxy optimization."""

from __future__ import annotations

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import spec_gaming

OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    df, summary = spec_gaming.simulate_proxy_optimization(
        n=2000, correlation=0.6, budget=200
    )
    df.to_csv(
        os.path.join(OUT_DIR, "spec_gaming_samples.csv"),
        index=False,
    )
    with open(os.path.join(OUT_DIR, "spec_gaming_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
