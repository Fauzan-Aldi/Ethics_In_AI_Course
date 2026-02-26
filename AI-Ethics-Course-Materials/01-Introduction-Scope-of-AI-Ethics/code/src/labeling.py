"""Labeling quality and inter-annotator agreement metrics."""

from __future__ import annotations

from typing import Iterable, List, Tuple

import numpy as np
import pandas as pd


def agreement_rate(
    labels_a: Iterable[int], labels_b: Iterable[int]
) -> float:
    a = np.asarray(list(labels_a))
    b = np.asarray(list(labels_b))
    if len(a) == 0:
        return float("nan")
    return float((a == b).mean())


def cohen_kappa(
    labels_a: Iterable[int], labels_b: Iterable[int]
) -> float:
    a = np.asarray(list(labels_a)).astype(int)
    b = np.asarray(list(labels_b)).astype(int)
    if len(a) == 0:
        return float("nan")
    p0 = (a == b).mean()
    p_yes = (a.mean() * b.mean())
    p_no = ((1 - a).mean() * (1 - b).mean())
    pe = p_yes + p_no
    if pe == 1:
        return float("nan")
    return float((p0 - pe) / (1 - pe))


def adjudication_summary(
    labels: Iterable[Iterable[int]],
) -> Tuple[pd.DataFrame, float]:
    matrix = np.asarray(list(labels)).astype(int)
    if matrix.ndim != 2:
        raise ValueError("labels must be 2D array-like")
    agreements = (matrix.max(axis=1) == matrix.min(axis=1)).astype(int)
    agreement = float(agreements.mean())
    majority = (matrix.mean(axis=1) >= 0.5).astype(int)
    df = pd.DataFrame(matrix, columns=[f"labeler_{i+1}" for i in range(matrix.shape[1])])
    df["majority"] = majority
    df["agreement"] = agreements
    return df, agreement
