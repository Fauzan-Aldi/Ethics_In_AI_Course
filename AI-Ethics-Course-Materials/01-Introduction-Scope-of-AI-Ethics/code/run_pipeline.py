#!/usr/bin/env python3
"""Run the end-to-end evaluation pipeline."""

from __future__ import annotations

import argparse
import os
import sys


ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from pipeline import run_pipeline  # noqa: E402


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run the AI ethics evaluation pipeline."
    )
    parser.add_argument(
        "--data",
        default=os.path.join(ROOT, "data", "compas-scores-two-years.csv"),
        help="Path to COMPAS-style CSV (optional).",
    )
    parser.add_argument(
        "--out",
        default=os.path.join(ROOT, "outputs"),
        help="Output directory for metrics and model card.",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.5,
        help="Decision threshold for positive class.",
    )
    parser.add_argument(
        "--no-plots",
        action="store_true",
        help="Disable plot generation.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_pipeline(
        args.data,
        args.out,
        args.threshold,
        make_plots=not args.no_plots,
    )


if __name__ == "__main__":
    main()
