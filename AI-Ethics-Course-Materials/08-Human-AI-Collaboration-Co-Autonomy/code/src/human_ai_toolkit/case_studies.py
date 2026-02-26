"""Domain case studies with quantitative evaluation templates."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

import numpy as np

from .metrics import (
    brier_score,
    expected_calibration_error,
    expected_cost,
    prevalence,
)
from .thresholds import (
    cost_sensitive_threshold,
    neyman_pearson_threshold,
    threshold_metrics,
)


@dataclass
class DomainCaseStudy:
    domain: str
    description: str
    scores: np.ndarray
    labels: np.ndarray
    harm_flags: np.ndarray


def _arr(values: list[float] | list[int]) -> np.ndarray:
    return np.asarray(values, dtype=float)


def default_case_studies() -> List[DomainCaseStudy]:
    return [
        DomainCaseStudy(
            domain="healthcare",
            description="Triage-assist model for urgent follow-up prioritization.",
            scores=_arr([0.94, 0.87, 0.81, 0.78, 0.71, 0.68, 0.61, 0.59, 0.52, 0.47, 0.41, 0.31]),
            labels=_arr([1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0]),
            harm_flags=_arr([0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0]),
        ),
        DomainCaseStudy(
            domain="education",
            description="Early-warning model for student dropout intervention.",
            scores=_arr([0.91, 0.84, 0.79, 0.74, 0.70, 0.65, 0.58, 0.54, 0.49, 0.44, 0.36, 0.27]),
            labels=_arr([1, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0]),
            harm_flags=_arr([0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0]),
        ),
        DomainCaseStudy(
            domain="elections",
            description="Content integrity model for misinformation escalation.",
            scores=_arr([0.96, 0.88, 0.83, 0.76, 0.72, 0.67, 0.63, 0.57, 0.53, 0.48, 0.39, 0.29]),
            labels=_arr([1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0]),
            harm_flags=_arr([0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0]),
        ),
        DomainCaseStudy(
            domain="autonomy",
            description="Human-autonomy support model for assistive automation handoff.",
            scores=_arr([0.92, 0.85, 0.80, 0.75, 0.69, 0.64, 0.60, 0.55, 0.50, 0.45, 0.38, 0.25]),
            labels=_arr([1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0]),
            harm_flags=_arr([0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0]),
        ),
        DomainCaseStudy(
            domain="cybersecurity",
            description="Alert prioritization for suspicious account activity.",
            scores=_arr([0.95, 0.89, 0.82, 0.77, 0.73, 0.66, 0.62, 0.56, 0.51, 0.46, 0.35, 0.22]),
            labels=_arr([1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0]),
            harm_flags=_arr([0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0]),
        ),
        DomainCaseStudy(
            domain="hiring_hr",
            description="Candidate screening model with fairness and false-positive constraints.",
            scores=_arr([0.90, 0.83, 0.79, 0.73, 0.68, 0.63, 0.59, 0.53, 0.47, 0.43, 0.34, 0.24]),
            labels=_arr([1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0]),
            harm_flags=_arr([0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0]),
        ),
        DomainCaseStudy(
            domain="biometric_id",
            description="Identity verification risk scoring for account recovery.",
            scores=_arr([0.93, 0.86, 0.80, 0.74, 0.71, 0.65, 0.61, 0.55, 0.49, 0.42, 0.33, 0.20]),
            labels=_arr([1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0]),
            harm_flags=_arr([0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0]),
        ),
        DomainCaseStudy(
            domain="autonomous_vehicles",
            description="Intervention policy for ADAS handoff and critical edge cases.",
            scores=_arr([0.97, 0.90, 0.84, 0.79, 0.75, 0.69, 0.63, 0.58, 0.52, 0.45, 0.32, 0.18]),
            labels=_arr([1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0]),
            harm_flags=_arr([0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0]),
        ),
    ]


def evaluate_case_study(
    case: DomainCaseStudy,
    alpha: float = 0.1,
    cost_fp: float = 2.0,
    cost_fn: float = 5.0,
) -> dict:
    np_result = neyman_pearson_threshold(case.scores, case.labels, alpha=alpha)
    cs_threshold = cost_sensitive_threshold(cost_fp=cost_fp, cost_fn=cost_fn)
    cs_result = threshold_metrics(case.scores, case.labels, threshold=cs_threshold)

    np_preds = (case.scores >= np_result.threshold).astype(int)
    selected = np_preds == 1
    harm_np = float(np.mean(case.harm_flags[selected])) if np.any(selected) else 0.0

    return {
        "domain": case.domain,
        "description": case.description,
        "n": int(len(case.labels)),
        "base_rate": prevalence(case.labels),
        "ece": expected_calibration_error(case.labels, case.scores, n_bins=6),
        "brier": brier_score(case.labels, case.scores),
        "np_alpha": float(alpha),
        "np_threshold": np_result.threshold,
        "np_recall": np_result.recall,
        "np_fpr": np_result.fpr,
        "np_f1": np_result.f1,
        "np_harm_rate_selected": harm_np,
        "cost_sensitive_threshold": cs_threshold,
        "cost_sensitive_recall": cs_result.recall,
        "cost_sensitive_fpr": cs_result.fpr,
        "cost_sensitive_expected_cost": expected_cost(
            case.labels,
            case.scores,
            threshold=cs_threshold,
            cost_fp=cost_fp,
            cost_fn=cost_fn,
        ),
    }


def evaluate_all_case_studies(alpha: float = 0.1) -> List[dict]:
    return [evaluate_case_study(case, alpha=alpha) for case in default_case_studies()]
