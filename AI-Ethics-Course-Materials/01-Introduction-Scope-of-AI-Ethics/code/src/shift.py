"""Shift detection utilities."""

from __future__ import annotations

from typing import Iterable

import numpy as np


def population_stability_index(
    train_vals: Iterable[float],
    deploy_vals: Iterable[float],
    bins: Iterable[float],
) -> float:
    train_vals = np.asarray(train_vals)
    deploy_vals = np.asarray(deploy_vals)
    p, _ = np.histogram(train_vals, bins=bins, density=True)
    q, _ = np.histogram(deploy_vals, bins=bins, density=True)
    p = np.clip(p, 1e-6, None)
    q = np.clip(q, 1e-6, None)
    return float(np.sum((q - p) * np.log(q / p)))
