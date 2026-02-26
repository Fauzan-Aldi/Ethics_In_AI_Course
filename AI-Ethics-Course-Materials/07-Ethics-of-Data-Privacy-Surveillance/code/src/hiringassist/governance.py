from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

import pandas as pd


def aia_summary(system_id: str, baseline_metrics: Dict[str, float], fairness_gaps: Dict[str, float]) -> Dict[str, object]:
    return {
        "system_id": system_id,
        "intended_use": "Hiring decision support for recruiter review (non-autonomous)",
        "key_risks": [
            "Potential subgroup disparity at fixed threshold",
            "Calibration degradation under distribution shift",
            "Drift-induced performance decay",
            "Documentation/process breakdown under rapid release pressure",
        ],
        "baseline_metrics": baseline_metrics,
        "fairness_gaps": fairness_gaps,
        "required_controls": [
            "Release gate with fairness + calibration constraints",
            "Daily drift monitoring with KS/PSI thresholds",
            "Incident escalation workflow",
            "Evidence manifest and retained decision logs",
        ],
    }


def write_json(path: Path, payload: Dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def write_markdown_summary(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def write_dataframe(path: Path, df: pd.DataFrame) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
