"""Off-policy evaluation utilities for logged bandit data."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


EPS = 1e-12


@dataclass
class OpeSummary:
    ips: float
    snips: float
    dr: float
    ess: float
    mean_weight: float
    max_weight: float

    def as_dict(self) -> dict:
        return {
            "ips": self.ips,
            "snips": self.snips,
            "dr": self.dr,
            "ess": self.ess,
            "mean_weight": self.mean_weight,
            "max_weight": self.max_weight,
        }


def _prepare(
    rewards: np.ndarray | list[float],
    logging_propensity: np.ndarray | list[float],
    target_propensity: np.ndarray | list[float],
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    r = np.asarray(rewards, dtype=float)
    p0 = np.asarray(logging_propensity, dtype=float)
    p1 = np.asarray(target_propensity, dtype=float)

    if not (r.shape == p0.shape == p1.shape):
        raise ValueError("rewards and propensities must have the same shape")
    if np.any(p0 <= 0):
        raise ValueError("logging propensities must be strictly positive")
    if np.any((p1 < 0) | (p1 > 1)):
        raise ValueError("target propensities must be in [0, 1]")
    return r, p0, p1


def importance_weights(
    logging_propensity: np.ndarray | list[float],
    target_propensity: np.ndarray | list[float],
    clip: float | None = None,
) -> np.ndarray:
    p0 = np.asarray(logging_propensity, dtype=float)
    p1 = np.asarray(target_propensity, dtype=float)

    if p0.shape != p1.shape:
        raise ValueError("propensity arrays must have matching shape")
    if np.any(p0 <= 0):
        raise ValueError("logging propensities must be strictly positive")

    w = p1 / np.maximum(p0, EPS)
    if clip is not None:
        if clip <= 0:
            raise ValueError("clip must be positive")
        w = np.minimum(w, clip)
    return w


def effective_sample_size(weights: np.ndarray | list[float]) -> float:
    w = np.asarray(weights, dtype=float)
    denom = float(np.sum(w**2))
    if denom <= EPS:
        return 0.0
    return float((np.sum(w) ** 2) / denom)


def ips_estimate(
    rewards: np.ndarray | list[float],
    logging_propensity: np.ndarray | list[float],
    target_propensity: np.ndarray | list[float],
    clip: float | None = None,
) -> float:
    r, p0, p1 = _prepare(rewards, logging_propensity, target_propensity)
    w = importance_weights(p0, p1, clip=clip)
    return float(np.mean(w * r))


def snips_estimate(
    rewards: np.ndarray | list[float],
    logging_propensity: np.ndarray | list[float],
    target_propensity: np.ndarray | list[float],
    clip: float | None = None,
) -> float:
    r, p0, p1 = _prepare(rewards, logging_propensity, target_propensity)
    w = importance_weights(p0, p1, clip=clip)
    norm = float(np.sum(w))
    if norm <= EPS:
        return 0.0
    return float(np.sum(w * r) / norm)


def dr_estimate(
    rewards: np.ndarray | list[float],
    q_hat: np.ndarray | list[float],
    logging_propensity: np.ndarray | list[float],
    target_propensity: np.ndarray | list[float],
    clip: float | None = None,
) -> float:
    r, p0, p1 = _prepare(rewards, logging_propensity, target_propensity)
    q = np.asarray(q_hat, dtype=float)
    if q.shape != r.shape:
        raise ValueError("q_hat must have same shape as rewards")

    w = importance_weights(p0, p1, clip=clip)
    return float(np.mean(q + w * (r - q)))


def ope_summary(
    rewards: np.ndarray | list[float],
    q_hat: np.ndarray | list[float],
    logging_propensity: np.ndarray | list[float],
    target_propensity: np.ndarray | list[float],
    clip: float | None = None,
) -> OpeSummary:
    r, p0, p1 = _prepare(rewards, logging_propensity, target_propensity)
    w = importance_weights(p0, p1, clip=clip)

    return OpeSummary(
        ips=ips_estimate(r, p0, p1, clip=clip),
        snips=snips_estimate(r, p0, p1, clip=clip),
        dr=dr_estimate(r, q_hat, p0, p1, clip=clip),
        ess=effective_sample_size(w),
        mean_weight=float(np.mean(w)),
        max_weight=float(np.max(w)),
    )
