"""Reporting helpers for metrics and lightweight model cards."""

from __future__ import annotations

import json
from typing import Any, Dict, Optional

import pandas as pd


def save_metrics_csv(df: pd.DataFrame, path: str) -> None:
    df.to_csv(path, index=False)


def build_model_card(
    model_name: str,
    overall_metrics: Dict[str, float],
    group_metrics: pd.DataFrame,
    data_summary: Dict[str, Any],
    limitations: Optional[str] = None,
) -> Dict[str, Any]:
    card = {
        "model_name": model_name,
        "data_summary": data_summary,
        "overall_metrics": overall_metrics,
        "group_metrics": group_metrics.to_dict(orient="records"),
    }
    if limitations:
        card["limitations"] = limitations
    return card


def save_json(data: Dict[str, Any], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, sort_keys=True)
