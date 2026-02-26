"""Synthetic data generation covering all major project dimensions."""

from __future__ import annotations

import math
from typing import Dict, Iterable, List

import numpy as np
import pandas as pd

from .config import PipelineConfig, scenario_adjustments


def clamp(values: np.ndarray | float, low: float, high: float) -> np.ndarray | float:
    """Clamp scalar/array into interval."""

    return np.clip(values, low, high)


def logistic(x: np.ndarray | float, midpoint: float, slope: float) -> np.ndarray | float:
    """Smooth bounded adoption curve."""

    return 1.0 / (1.0 + np.exp(-(x - midpoint) / slope))


def generate_country_panel(cfg: PipelineConfig) -> pd.DataFrame:
    """Generate deterministic country-year panel with macro/labor/ecology variables."""

    rng = np.random.default_rng(cfg.seed)
    years = np.arange(cfg.year_start, cfg.year_end + 1)
    rows: List[Dict[str, float | str | int]] = []

    for spec in cfg.countries:
        country_noise = rng.normal(0.0, 0.02)
        for year in years:
            t = float(year - cfg.year_start)

            diffusion_midpoint = 4.8 - 1.2 * spec.tech_frontier_score + country_noise
            adoption = spec.tech_frontier_score * logistic(t, midpoint=diffusion_midpoint, slope=1.9)
            adoption += rng.normal(0.0, 0.018)
            adoption = float(clamp(adoption, 0.02, 0.98))

            productivity_index = 100.0 + 2.6 * t + 14.5 * adoption + rng.normal(0.0, 1.3)
            productivity_growth = 0.010 + 0.014 * adoption + rng.normal(0.0, 0.004)
            gdp_trillions = spec.base_gdp_trillions * ((1.0 + productivity_growth) ** t)

            population_growth = 0.004 + (0.002 if spec.income_group != "High income" else -0.001)
            population_growth += rng.normal(0.0, 0.001)
            population_millions = spec.base_population_millions * ((1.0 + population_growth) ** t)

            gdp_per_capita = gdp_trillions * 1_000_000.0 / population_millions

            labor_exposure = float(clamp(0.22 + 0.58 * adoption + rng.normal(0.0, 0.03), 0.08, 0.95))
            entry_hiring_index = float(clamp(100.0 - 24.0 * adoption + rng.normal(0.0, 3.2), 45.0, 120.0))
            unemployment_rate_pct = float(clamp(8.5 - 2.2 * adoption + rng.normal(0.0, 0.45), 2.0, 16.0))
            wage_share_pct = float(clamp(60.0 - 6.0 * adoption + rng.normal(0.0, 1.2), 40.0, 75.0))

            gini = float(clamp(spec.base_gini + 0.085 * adoption + rng.normal(0.0, 0.008), 0.22, 0.72))
            theil = float(clamp(0.15 + 0.35 * adoption + rng.normal(0.0, 0.02), 0.05, 1.2))

            data_center_twh = float(max(0.8, 2.8 + 38.0 * adoption + 0.07 * gdp_trillions + rng.normal(0.0, 1.6)))
            grid_kg_co2_per_kwh = float(
                clamp(spec.base_grid_kg_co2_per_kwh - 0.014 * t + rng.normal(0.0, 0.012), 0.08, 0.92)
            )
            data_center_tco2 = float(data_center_twh * 1_000_000_000.0 * grid_kg_co2_per_kwh / 1000.0)
            water_million_m3 = float(max(0.1, 0.38 * data_center_twh + rng.normal(0.0, 0.25)))

            cloud_dependency_ratio = float(
                clamp(spec.base_cloud_dependency_ratio + 0.11 * adoption + rng.normal(0.0, 0.02), 0.15, 0.95)
            )
            hhi_cloud = float(clamp(1850 + 1600 * cloud_dependency_ratio + rng.normal(0.0, 95.0), 900, 5000))
            hhi_accelerators = float(clamp(2400 + 1900 * adoption + rng.normal(0.0, 120.0), 1200, 6500))

            policy_readiness_index = float(
                clamp(45.0 + 37.0 * adoption - 15.0 * cloud_dependency_ratio + rng.normal(0.0, 3.5), 10.0, 100.0)
            )
            resilience_index = float(
                clamp(58.0 + 14.0 * (1.0 - cloud_dependency_ratio) + rng.normal(0.0, 3.0), 15.0, 100.0)
            )

            rows.append(
                {
                    "country": spec.country,
                    "region": spec.region,
                    "income_group": spec.income_group,
                    "year": int(year),
                    "gdp_trillions_usd": round(float(gdp_trillions), 4),
                    "population_millions": round(float(population_millions), 3),
                    "gdp_per_capita_usd": round(float(gdp_per_capita), 2),
                    "productivity_index": round(float(productivity_index), 3),
                    "ai_adoption_index": round(adoption, 4),
                    "labor_exposure_index": round(labor_exposure, 4),
                    "entry_hiring_index": round(entry_hiring_index, 3),
                    "unemployment_rate_pct": round(unemployment_rate_pct, 3),
                    "wage_share_pct": round(wage_share_pct, 3),
                    "gini": round(gini, 4),
                    "theil": round(theil, 4),
                    "data_center_twh": round(data_center_twh, 3),
                    "grid_kg_co2_per_kwh": round(grid_kg_co2_per_kwh, 4),
                    "data_center_tco2": round(data_center_tco2, 2),
                    "water_million_m3": round(water_million_m3, 4),
                    "cloud_dependency_ratio": round(cloud_dependency_ratio, 4),
                    "hhi_cloud": round(hhi_cloud, 2),
                    "hhi_accelerators": round(hhi_accelerators, 2),
                    "policy_readiness_index": round(policy_readiness_index, 3),
                    "resilience_index": round(resilience_index, 3),
                }
            )

    panel = pd.DataFrame(rows).sort_values(["country", "year"]).reset_index(drop=True)
    return panel


def _sector_shares(sectors: Iterable[str]) -> Dict[str, float]:
    """Sector output share priors used to derive synthetic output volume."""

    priors = {
        "Agriculture": 0.06,
        "Manufacturing": 0.18,
        "Energy": 0.08,
        "Logistics": 0.11,
        "Finance": 0.11,
        "Healthcare": 0.12,
        "Education": 0.10,
        "Public Services": 0.10,
        "Software": 0.06,
        "Retail": 0.05,
        "Media": 0.03,
    }
    total = sum(priors.get(s, 0.05) for s in sectors)
    return {s: priors.get(s, 0.05) / total for s in sectors}


def generate_sector_panel(cfg: PipelineConfig, country_panel: pd.DataFrame) -> pd.DataFrame:
    """Create sector-country-year panel with exposure and productivity detail."""

    rng = np.random.default_rng(cfg.seed + 7)
    shares = _sector_shares(cfg.sectors)

    sector_characteristics: Dict[str, Dict[str, float]] = {
        "Agriculture": {"base_exposure": 0.32, "base_aug": 0.48},
        "Manufacturing": {"base_exposure": 0.57, "base_aug": 0.44},
        "Energy": {"base_exposure": 0.51, "base_aug": 0.40},
        "Logistics": {"base_exposure": 0.64, "base_aug": 0.38},
        "Finance": {"base_exposure": 0.71, "base_aug": 0.61},
        "Healthcare": {"base_exposure": 0.46, "base_aug": 0.65},
        "Education": {"base_exposure": 0.41, "base_aug": 0.68},
        "Public Services": {"base_exposure": 0.49, "base_aug": 0.57},
        "Software": {"base_exposure": 0.76, "base_aug": 0.71},
        "Retail": {"base_exposure": 0.58, "base_aug": 0.47},
        "Media": {"base_exposure": 0.67, "base_aug": 0.59},
    }

    rows: List[Dict[str, float | str | int]] = []

    for _, row in country_panel.iterrows():
        for sector in cfg.sectors:
            sec = sector_characteristics[sector]
            exposure = float(clamp(sec["base_exposure"] + 0.22 * row["ai_adoption_index"] + rng.normal(0.0, 0.025), 0.05, 0.97))
            augmentation = float(clamp(sec["base_aug"] + 0.18 * row["ai_adoption_index"] + rng.normal(0.0, 0.03), 0.05, 0.98))
            displacement_risk = float(clamp(exposure * (1.0 - augmentation) + rng.normal(0.0, 0.02), 0.01, 0.95))

            output_share = shares[sector]
            sector_output_trillions = row["gdp_trillions_usd"] * output_share
            sector_productivity = float(
                clamp(90.0 + 30.0 * row["ai_adoption_index"] * augmentation + rng.normal(0.0, 2.5), 45.0, 190.0)
            )
            sector_employment_millions = float(
                max(0.02, row["population_millions"] * output_share * (0.16 + 0.3 * (1.0 - displacement_risk)))
            )

            rows.append(
                {
                    "country": row["country"],
                    "year": int(row["year"]),
                    "sector": sector,
                    "sector_output_share": round(output_share, 5),
                    "sector_output_trillions_usd": round(float(sector_output_trillions), 5),
                    "sector_productivity_index": round(sector_productivity, 4),
                    "sector_employment_millions": round(sector_employment_millions, 4),
                    "task_exposure_index": round(exposure, 4),
                    "augmentation_index": round(augmentation, 4),
                    "displacement_risk_index": round(displacement_risk, 4),
                }
            )

    return pd.DataFrame(rows).sort_values(["country", "year", "sector"]).reset_index(drop=True)


def generate_occupation_exposure(cfg: PipelineConfig) -> pd.DataFrame:
    """Occupation-level sheet for labor-risk and training analysis."""

    rng = np.random.default_rng(cfg.seed + 13)

    meta = {
        "Data Entry Clerk": ("Public Services", 0.88, 0.34, 0.80),
        "Administrative Assistant": ("Public Services", 0.74, 0.42, 0.62),
        "Customer Support Agent": ("Retail", 0.69, 0.48, 0.57),
        "Junior Analyst": ("Finance", 0.71, 0.64, 0.71),
        "Software Engineer": ("Software", 0.63, 0.78, 0.46),
        "Nurse": ("Healthcare", 0.44, 0.59, 0.39),
        "Teacher": ("Education", 0.35, 0.67, 0.41),
        "Machine Operator": ("Manufacturing", 0.58, 0.43, 0.53),
        "Warehouse Associate": ("Logistics", 0.66, 0.37, 0.65),
        "Policy Officer": ("Public Services", 0.47, 0.70, 0.36),
        "Content Moderator": ("Media", 0.79, 0.46, 0.52),
        "Financial Advisor": ("Finance", 0.55, 0.72, 0.28),
    }

    rows: List[Dict[str, float | str]] = []
    for occ in cfg.occupations:
        sector, exposure, augmentation, entry_share = meta[occ]
        exposure = float(clamp(exposure + rng.normal(0.0, 0.03), 0.05, 0.98))
        augmentation = float(clamp(augmentation + rng.normal(0.0, 0.03), 0.05, 0.98))
        entry_share = float(clamp(entry_share + rng.normal(0.0, 0.04), 0.05, 0.95))
        displacement = float(clamp(exposure * (1.0 - augmentation), 0.01, 0.95))

        rows.append(
            {
                "occupation": occ,
                "sector": sector,
                "exposure_index": round(exposure, 4),
                "augmentation_index": round(augmentation, 4),
                "displacement_risk_index": round(displacement, 4),
                "entry_level_share": round(entry_share, 4),
                "women_share": round(float(clamp(0.48 + rng.normal(0.0, 0.11), 0.1, 0.9)), 4),
                "median_wage_usd": round(float(21000 + 85000 * augmentation + rng.normal(0.0, 4000.0)), 2),
                "reskilling_difficulty": round(float(clamp(0.3 + 0.5 * displacement + rng.normal(0.0, 0.05), 0.05, 0.98)), 4),
            }
        )

    occ_df = pd.DataFrame(rows).sort_values(["sector", "occupation"]).reset_index(drop=True)
    return occ_df


def generate_compute_stack(country_panel: pd.DataFrame, seed: int) -> pd.DataFrame:
    """Generate compute-stack concentration and dependency panel."""

    rng = np.random.default_rng(seed + 21)
    rows: List[Dict[str, float | int | str]] = []

    for _, row in country_panel.iterrows():
        cloud_top3_share = float(clamp(0.58 + 0.36 * row["cloud_dependency_ratio"] + rng.normal(0.0, 0.02), 0.45, 0.98))
        accel_top2_share = float(clamp(0.65 + 0.26 * row["ai_adoption_index"] + rng.normal(0.0, 0.02), 0.5, 0.99))
        fab_dependency_share = float(clamp(0.54 + 0.31 * row["ai_adoption_index"] + rng.normal(0.0, 0.025), 0.45, 0.98))
        geopolitical_risk = float(
            clamp(0.25 + 0.5 * row["cloud_dependency_ratio"] + 0.2 * (fab_dependency_share - 0.5) + rng.normal(0.0, 0.03), 0.05, 0.98)
        )

        rows.append(
            {
                "country": row["country"],
                "year": int(row["year"]),
                "cloud_top3_share": round(cloud_top3_share, 4),
                "accelerator_top2_share": round(accel_top2_share, 4),
                "fab_dependency_share": round(fab_dependency_share, 4),
                "geopolitical_risk_index": round(geopolitical_risk, 4),
                "hhi_cloud": round(float(row["hhi_cloud"]), 2),
                "hhi_accelerators": round(float(row["hhi_accelerators"]), 2),
            }
        )

    return pd.DataFrame(rows).sort_values(["country", "year"]).reset_index(drop=True)


def generate_policy_scenarios(country_panel: pd.DataFrame, cfg: PipelineConfig) -> pd.DataFrame:
    """Create policy stress-test scenarios from aggregate yearly baseline."""

    adjustments = scenario_adjustments()
    base = (
        country_panel.groupby("year", as_index=False)
        .agg(
            avg_adoption=("ai_adoption_index", "mean"),
            avg_gini=("gini", "mean"),
            total_gdp_t=("gdp_trillions_usd", "sum"),
            total_dc_tco2=("data_center_tco2", "sum"),
            avg_entry_hiring=("entry_hiring_index", "mean"),
        )
        .sort_values("year")
    )

    rows: List[Dict[str, float | int | str]] = []
    for scenario in cfg.scenario_names:
        knobs = adjustments[scenario]
        for _, row in base.iterrows():
            rows.append(
                {
                    "scenario": scenario,
                    "year": int(row["year"]),
                    "adoption_index": round(float(clamp(row["avg_adoption"] * knobs["adoption_multiplier"], 0.0, 1.0)), 4),
                    "gdp_trillions_usd": round(float(row["total_gdp_t"] * knobs["gdp_multiplier"]), 4),
                    "gini": round(float(clamp(row["avg_gini"] + knobs["inequality_shift"], 0.2, 0.75)), 4),
                    "data_center_tco2": round(float(row["total_dc_tco2"] * knobs["co2_multiplier"]), 2),
                    "entry_hiring_index": round(float(row["avg_entry_hiring"] * knobs["entry_hiring_multiplier"]), 4),
                }
            )

    return pd.DataFrame(rows).sort_values(["scenario", "year"]).reset_index(drop=True)


def generate_stress_test_matrix() -> pd.DataFrame:
    """Static scenario stress-test matrix used by notebook and report tables."""

    return pd.DataFrame(
        [
            {
                "scenario": "Broad-based transition",
                "adoption_productivity": "Moderate-fast diffusion with complementary investments",
                "labor_distribution": "Net reallocation with managed displacement",
                "compute_structure": "Concentration persists but interoperability improves",
                "ecology_profile": "Demand rises, moderated by cleaner power",
            },
            {
                "scenario": "Concentrated acceleration",
                "adoption_productivity": "Frontier-led gains with slower SME catch-up",
                "labor_distribution": "Entry-level contraction and wider wage dispersion",
                "compute_structure": "High switching costs reinforce market power",
                "ecology_profile": "Rebound dominates unless strict constraints",
            },
            {
                "scenario": "Fragmented slowdown",
                "adoption_productivity": "Uneven adoption due to policy and financing gaps",
                "labor_distribution": "Lower displacement, weaker productivity lift",
                "compute_structure": "Geopolitical frictions increase fragmentation",
                "ecology_profile": "Slower capacity growth with infrastructure bottlenecks",
            },
        ]
    )
