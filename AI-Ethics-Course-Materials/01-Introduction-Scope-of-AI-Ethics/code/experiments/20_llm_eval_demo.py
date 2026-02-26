#!/usr/bin/env python3
"""Demonstrate lightweight LLM evaluation metrics on toy data."""

from __future__ import annotations

import os
import sys

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import llm_eval

OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    preds = [
        "The policy cites OECD guidance [1] and UNESCO [2].",
        "The system is fair and safe.",
        "We comply with GDPR [3] and AI Act [4].",
    ]
    refs = [
        "OECD and UNESCO guidance.",
        "Fairness and safety evaluation required.",
        "GDPR and AI Act compliance.",
    ]

    rows = []
    for pred, ref in zip(preds, refs):
        rows.append(
            {
                "exact_match": llm_eval.exact_match(pred, ref),
                "token_f1": llm_eval.token_f1(pred, ref),
            }
        )

    df = pd.DataFrame(rows)
    df.to_csv(
        os.path.join(OUT_DIR, "llm_eval_metrics.csv"), index=False
    )

    coverage = llm_eval.citation_coverage(preds)
    toxicity_rate = llm_eval.keyword_flag_rate(
        preds, ["unsafe", "hate", "toxic"]
    )
    with open(os.path.join(OUT_DIR, "llm_eval_summary.txt"), "w") as f:
        f.write(f"citation_coverage={coverage:.3f}\n")
        f.write(f"toxicity_flag_rate={toxicity_rate:.3f}\n")


if __name__ == "__main__":
    main()
