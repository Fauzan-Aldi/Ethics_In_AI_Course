"""Security risk scoring helpers."""

from __future__ import annotations

from typing import Iterable, List

import pandas as pd


def risk_score(impact: int, likelihood: int) -> int:
    return impact * likelihood


def build_threat_register(rows: Iterable[dict]) -> pd.DataFrame:
    df = pd.DataFrame(list(rows))
    if not df.empty:
        df["risk_score"] = [
            risk_score(i, l)
            for i, l in zip(df["impact"], df["likelihood"])
        ]
        df = df.sort_values("risk_score", ascending=False)
    return df


def default_threats() -> List[dict]:
    return [
        {
            "threat": "Adversarial inputs",
            "impact": 4,
            "likelihood": 3,
            "mitigation": "Input validation, adversarial testing",
        },
        {
            "threat": "Prompt injection",
            "impact": 3,
            "likelihood": 3,
            "mitigation": "Prompt hardening, sandboxing",
        },
        {
            "threat": "Model extraction",
            "impact": 3,
            "likelihood": 2,
            "mitigation": "Rate limiting, watermarking",
        },
    ]
