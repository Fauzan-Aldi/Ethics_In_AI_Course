from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class PipelineConfig:
    """Configuration for the end-to-end HiringAssist accountability pipeline."""

    seed: int = 42
    n_rows: int = 12000
    train_ratio: float = 0.70
    val_ratio: float = 0.15
    test_ratio: float = 0.15

    threshold_baseline: float = 0.50

    drift_ks_threshold: float = 0.10
    drift_psi_threshold: float = 0.20

    fairness_weight: float = 0.65
    utility_weight: float = 0.35

    output_dir: Path = field(default_factory=lambda: Path("code/complete_pipeline_outputs"))


NUMERIC_FEATURES = [
    "years_exp",
    "test_score",
    "portfolio_score",
    "gap_months",
]

CATEGORICAL_FEATURES = [
    "education",
    "job_family",
    "gender",
    "age_band",
    "eth_group",
]

PROTECTED_GROUPS = ["gender", "age_band", "eth_group"]

TARGET_COLUMN = "label"
