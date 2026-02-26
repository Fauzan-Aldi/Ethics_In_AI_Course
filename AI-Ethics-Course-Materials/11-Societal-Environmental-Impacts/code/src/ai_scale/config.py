"""Configuration objects for the AI-at-scale synthetic analysis pipeline."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass(frozen=True)
class CountrySpec:
    """Static country profile used to seed synthetic panel trajectories."""

    country: str
    region: str
    income_group: str
    base_gdp_trillions: float
    base_population_millions: float
    base_gini: float
    base_grid_kg_co2_per_kwh: float
    base_cloud_dependency_ratio: float
    tech_frontier_score: float


@dataclass(frozen=True)
class PipelineConfig:
    """Top-level deterministic configuration for all generated artifacts."""

    seed: int = 42
    year_start: int = 2018
    year_end: int = 2032
    countries: List[CountrySpec] = field(default_factory=list)
    sectors: List[str] = field(
        default_factory=lambda: [
            "Agriculture",
            "Manufacturing",
            "Energy",
            "Logistics",
            "Finance",
            "Healthcare",
            "Education",
            "Public Services",
            "Software",
            "Retail",
            "Media",
        ]
    )
    occupations: List[str] = field(
        default_factory=lambda: [
            "Data Entry Clerk",
            "Administrative Assistant",
            "Customer Support Agent",
            "Junior Analyst",
            "Software Engineer",
            "Nurse",
            "Teacher",
            "Machine Operator",
            "Warehouse Associate",
            "Policy Officer",
            "Content Moderator",
            "Financial Advisor",
        ]
    )
    scenario_names: List[str] = field(
        default_factory=lambda: [
            "baseline",
            "inclusion_push",
            "concentration_shock",
            "green_transition",
            "geopolitical_fragmentation",
        ]
    )


def default_countries() -> List[CountrySpec]:
    """Return a diverse country set so all report dimensions are represented."""

    return [
        CountrySpec("United States", "North America", "High income", 22.0, 331.0, 0.41, 0.40, 0.33, 0.97),
        CountrySpec("Germany", "Europe", "High income", 4.3, 84.0, 0.31, 0.33, 0.37, 0.89),
        CountrySpec("United Kingdom", "Europe", "High income", 3.1, 67.0, 0.35, 0.29, 0.40, 0.87),
        CountrySpec("Japan", "East Asia", "High income", 4.9, 125.0, 0.33, 0.43, 0.41, 0.86),
        CountrySpec("China", "East Asia", "Upper middle", 17.7, 1412.0, 0.39, 0.57, 0.46, 0.90),
        CountrySpec("India", "South Asia", "Lower middle", 3.4, 1390.0, 0.48, 0.63, 0.52, 0.74),
        CountrySpec("Brazil", "Latin America", "Upper middle", 2.0, 214.0, 0.53, 0.46, 0.49, 0.70),
        CountrySpec("Mexico", "Latin America", "Upper middle", 1.5, 128.0, 0.47, 0.43, 0.51, 0.69),
        CountrySpec("South Africa", "Africa", "Upper middle", 0.42, 61.0, 0.62, 0.71, 0.58, 0.67),
        CountrySpec("Kenya", "Africa", "Lower middle", 0.12, 55.0, 0.40, 0.50, 0.62, 0.58),
        CountrySpec("Nigeria", "Africa", "Lower middle", 0.48, 223.0, 0.36, 0.56, 0.61, 0.57),
        CountrySpec("Indonesia", "Southeast Asia", "Upper middle", 1.4, 277.0, 0.38, 0.52, 0.55, 0.66),
    ]


def default_config(seed: int = 42) -> PipelineConfig:
    """Build default deterministic pipeline config."""

    return PipelineConfig(seed=seed, countries=default_countries())


def scenario_adjustments() -> Dict[str, Dict[str, float]]:
    """Global multiplicative scenario knobs for policy stress-testing outputs."""

    return {
        "baseline": {
            "adoption_multiplier": 1.00,
            "gdp_multiplier": 1.00,
            "inequality_shift": 0.000,
            "co2_multiplier": 1.00,
            "entry_hiring_multiplier": 1.00,
        },
        "inclusion_push": {
            "adoption_multiplier": 1.05,
            "gdp_multiplier": 1.03,
            "inequality_shift": -0.012,
            "co2_multiplier": 0.90,
            "entry_hiring_multiplier": 1.08,
        },
        "concentration_shock": {
            "adoption_multiplier": 0.98,
            "gdp_multiplier": 1.01,
            "inequality_shift": 0.018,
            "co2_multiplier": 1.07,
            "entry_hiring_multiplier": 0.88,
        },
        "green_transition": {
            "adoption_multiplier": 1.02,
            "gdp_multiplier": 1.01,
            "inequality_shift": -0.004,
            "co2_multiplier": 0.76,
            "entry_hiring_multiplier": 1.02,
        },
        "geopolitical_fragmentation": {
            "adoption_multiplier": 0.92,
            "gdp_multiplier": 0.95,
            "inequality_shift": 0.011,
            "co2_multiplier": 1.03,
            "entry_hiring_multiplier": 0.93,
        },
    }
