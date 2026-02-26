#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from src.hiringassist import PipelineConfig, run_complete_pipeline


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the complete HiringAssist accountability pipeline.")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("code/complete_pipeline_outputs"),
        help="Directory for generated artifacts",
    )
    parser.add_argument("--rows", type=int, default=12000, help="Synthetic dataset size")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    cfg = PipelineConfig(seed=args.seed, n_rows=args.rows, output_dir=args.output_dir)
    result = run_complete_pipeline(cfg)

    print("[ok] Complete pipeline finished")
    print(f"[ok] Output dir: {result['output_dir']}")
    print(f"[ok] Baseline threshold: {result['baseline_threshold']:.3f}")
    print(f"[ok] Mitigated threshold: {result['mitigated_threshold']:.3f}")


if __name__ == "__main__":
    main()
