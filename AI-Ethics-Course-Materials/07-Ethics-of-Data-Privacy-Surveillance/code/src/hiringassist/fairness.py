from __future__ import annotations

from typing import Dict, Iterable, Tuple

import numpy as np
import pandas as pd

from .config import PROTECTED_GROUPS
from .metrics import subgroup_outcomes


def _max_gap(values: pd.Series) -> float:
    if len(values) < 2:
        return 0.0
    return float(values.max() - values.min())


def fairness_table(df: pd.DataFrame, label_col: str, pred_col: str, proba_col: str) -> pd.DataFrame:
    frames = []
    for group in PROTECTED_GROUPS:
        frames.append(subgroup_outcomes(df, label_col, pred_col, proba_col, group))
    return pd.concat(frames, ignore_index=True)


def fairness_gaps(table: pd.DataFrame) -> Dict[str, float]:
    gaps: Dict[str, float] = {}
    for group, chunk in table.groupby("group"):
        gaps[f"{group}_selection_gap"] = _max_gap(chunk["selection_rate"])
        gaps[f"{group}_tpr_gap"] = _max_gap(chunk["tpr"])
        gaps[f"{group}_fpr_gap"] = _max_gap(chunk["fpr"])
    return gaps


def disparity_objective(gaps: Dict[str, float]) -> float:
    if not gaps:
        return 0.0
    # Blend selection, TPR, and FPR disparities as a single governance proxy.
    return float(np.mean(list(gaps.values())))


def threshold_search(
    val_df: pd.DataFrame,
    proba_col: str,
    label_col: str,
    fairness_weight: float,
    utility_weight: float,
    threshold_grid: Iterable[float] | None = None,
) -> Tuple[float, pd.DataFrame]:
    """Search threshold on validation set with utility/fairness trade-off."""
    if threshold_grid is None:
        threshold_grid = np.linspace(0.25, 0.80, 56)

    rows = []
    y_true = val_df[label_col].to_numpy()
    proba = val_df[proba_col].to_numpy()

    for t in threshold_grid:
        yhat = (proba >= t).astype(int)
        local = val_df.copy()
        local["pred"] = yhat
        table = fairness_table(local, label_col=label_col, pred_col="pred", proba_col=proba_col)
        gaps = fairness_gaps(table)
        disparity = disparity_objective(gaps)
        utility = float((yhat == y_true).mean())
        objective = fairness_weight * disparity - utility_weight * utility
        rows.append(
            {
                "threshold": float(t),
                "disparity_objective": disparity,
                "utility": utility,
                "combined_objective": objective,
            }
        )

    search_df = pd.DataFrame(rows).sort_values("combined_objective", ascending=True).reset_index(drop=True)
    best_threshold = float(search_df.iloc[0]["threshold"])
    return best_threshold, search_df
