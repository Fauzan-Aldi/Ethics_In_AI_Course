"""Human-in-the-loop performance summaries."""

from __future__ import annotations

from typing import Iterable, Dict

import numpy as np
import pandas as pd


def override_rate(
    model_decisions: Iterable[int],
    human_decisions: Iterable[int],
) -> float:
    model_decisions = np.asarray(list(model_decisions)).astype(int)
    human_decisions = np.asarray(list(human_decisions)).astype(int)
    if len(model_decisions) == 0:
        return float("nan")
    return float((model_decisions != human_decisions).mean())


def acceptance_rate(
    model_decisions: Iterable[int],
    human_decisions: Iterable[int],
) -> float:
    model_decisions = np.asarray(list(model_decisions)).astype(int)
    human_decisions = np.asarray(list(human_decisions)).astype(int)
    if len(model_decisions) == 0:
        return float("nan")
    return float((model_decisions == human_decisions).mean())


def decision_time_summary(times: Iterable[float]) -> Dict[str, float]:
    times = np.asarray(list(times)).astype(float)
    if len(times) == 0:
        return {"mean": float("nan"), "p95": float("nan")}
    return {
        "mean": float(times.mean()),
        "p95": float(np.quantile(times, 0.95)),
    }


def human_factors_dashboard(
    model_decisions: Iterable[int],
    human_decisions: Iterable[int],
    times: Iterable[float],
) -> pd.DataFrame:
    summary = decision_time_summary(times)
    return pd.DataFrame(
        [
            {
                "acceptance_rate": acceptance_rate(
                    model_decisions, human_decisions
                ),
                "override_rate": override_rate(
                    model_decisions, human_decisions
                ),
                "mean_time": summary["mean"],
                "p95_time": summary["p95"],
            }
        ]
    )
