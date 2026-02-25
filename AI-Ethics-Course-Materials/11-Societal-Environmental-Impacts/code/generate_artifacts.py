#!/usr/bin/env python3
"""Generate deterministic synthetic data, report figures, and LaTeX table fragments."""

from pathlib import Path
import math

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SEED = 42
rng = np.random.default_rng(SEED)

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "outputs" / "figures"
TAB_DIR = ROOT / "outputs" / "tables"

for directory in (DATA_DIR, FIG_DIR, TAB_DIR):
    directory.mkdir(parents=True, exist_ok=True)

countries = [
    ("United States", 22.0, 0.90),
    ("Germany", 4.2, 0.78),
    ("India", 3.3, 0.62),
    ("Brazil", 1.9, 0.58),
    ("Kenya", 0.11, 0.42),
]
years = list(range(2018, 2031))

rows = []
for country, base_gdp_trillions, frontier_scale in countries:
    base_pop_m = {
        "United States": 330,
        "Germany": 83,
        "India": 1380,
        "Brazil": 212,
        "Kenya": 53,
    }[country]

    for year in years:
        t = year - 2018
        adoption = frontier_scale / (1.0 + math.exp(-(t - 5) / 1.8))
        adoption = np.clip(adoption + rng.normal(0.0, 0.015), 0.0, 1.0)

        gdp_growth = 0.017 + 0.012 * adoption + rng.normal(0.0, 0.005)
        gdp_trillions = base_gdp_trillions * ((1.0 + gdp_growth) ** t)

        pop_m = base_pop_m * ((1.0 + 0.005 + rng.normal(0.0, 0.0015)) ** t)
        gdp_per_capita = (gdp_trillions * 1_000_000_000_000) / (pop_m * 1_000_000)

        unemployment = 7.5 - 1.8 * adoption + rng.normal(0.0, 0.35)
        unemployment = float(np.clip(unemployment, 2.5, 15.0))

        gini = 0.31 + 0.06 * adoption + rng.normal(0.0, 0.01)
        gini = float(np.clip(gini, 0.22, 0.65))

        data_center_twh = 4.0 + 32.0 * adoption + rng.normal(0.0, 1.0)
        data_center_twh = float(max(0.5, data_center_twh))

        grid_kg_co2_per_kwh = 0.52 - 0.016 * t + rng.normal(0.0, 0.015)
        grid_kg_co2_per_kwh = float(np.clip(grid_kg_co2_per_kwh, 0.12, 0.8))

        dc_tco2 = data_center_twh * 1_000_000 * grid_kg_co2_per_kwh

        rows.append(
            {
                "country": country,
                "year": year,
                "gdp_trillions_usd": round(gdp_trillions, 4),
                "population_millions": round(pop_m, 3),
                "gdp_per_capita_usd": round(gdp_per_capita, 2),
                "unemployment_rate_pct": round(unemployment, 2),
                "ai_adoption_index": round(float(adoption), 4),
                "gini": round(gini, 4),
                "data_center_twh": round(data_center_twh, 3),
                "grid_kg_co2_per_kwh": round(grid_kg_co2_per_kwh, 4),
                "data_center_tco2": round(dc_tco2, 2),
            }
        )

panel = pd.DataFrame(rows)
panel.to_csv(DATA_DIR / "panel_country_year.csv", index=False)

plt.style.use("seaborn-v0_8-whitegrid")

# fig_A3_gdp_pc.png
fig, ax = plt.subplots(figsize=(8, 4.5))
for country, grp in panel.groupby("country"):
    ax.plot(grp["year"], grp["gdp_per_capita_usd"], label=country)
ax.set_title("GDP per Capita (Synthetic Panel)")
ax.set_xlabel("Year")
ax.set_ylabel("USD")
ax.legend(fontsize=8, ncol=2)
fig.tight_layout()
fig.savefig(FIG_DIR / "fig_A3_gdp_pc.png", dpi=220)
plt.close(fig)

# fig_A3_ai_adoption.png
fig, ax = plt.subplots(figsize=(8, 4.5))
for country, grp in panel.groupby("country"):
    ax.plot(grp["year"], grp["ai_adoption_index"], label=country)
ax.set_title("AI Adoption Index by Country")
ax.set_xlabel("Year")
ax.set_ylabel("Adoption Index")
ax.legend(fontsize=8, ncol=2)
fig.tight_layout()
fig.savefig(FIG_DIR / "fig_A3_ai_adoption.png", dpi=220)
plt.close(fig)

# fig_B2_entry_shock_vs_exposure.png
occ_n = 40
exposure = rng.uniform(0.05, 0.95, size=occ_n)
entry_shock = -4.0 - 12.0 * exposure + rng.normal(0.0, 1.5, size=occ_n)
fig, ax = plt.subplots(figsize=(7.5, 4.5))
ax.scatter(exposure, entry_shock, alpha=0.75)
coeff = np.polyfit(exposure, entry_shock, 1)
line_x = np.linspace(0.0, 1.0, 100)
line_y = coeff[0] * line_x + coeff[1]
ax.plot(line_x, line_y, color="black", linewidth=1.5)
ax.set_title("Entry-Level Employment Shock vs Exposure")
ax.set_xlabel("Exposure Index")
ax.set_ylabel("Post-Pre Employment Change (%)")
fig.tight_layout()
fig.savefig(FIG_DIR / "fig_B2_entry_shock_vs_exposure.png", dpi=220)
plt.close(fig)

# fig_C1_gini_vs_adoption.png
fig, ax = plt.subplots(figsize=(7.5, 4.5))
ax.scatter(panel["ai_adoption_index"], panel["gini"], alpha=0.7)
coef = np.polyfit(panel["ai_adoption_index"], panel["gini"], 1)
xv = np.linspace(panel["ai_adoption_index"].min(), panel["ai_adoption_index"].max(), 100)
yv = coef[0] * xv + coef[1]
ax.plot(xv, yv, color="black", linewidth=1.3)
ax.set_title("Inequality Proxy vs AI Adoption")
ax.set_xlabel("AI Adoption Index")
ax.set_ylabel("Gini")
fig.tight_layout()
fig.savefig(FIG_DIR / "fig_C1_gini_vs_adoption.png", dpi=220)
plt.close(fig)

# fig_C2_theil_over_time.png
def theil_index(values: pd.Series) -> float:
    vals = values.to_numpy(dtype=float)
    mu = vals.mean()
    ratio = np.clip(vals / mu, 1e-10, None)
    return float(np.mean(ratio * np.log(ratio)))

theil = panel.groupby("year")["gdp_per_capita_usd"].apply(theil_index).reset_index(name="theil")
fig, ax = plt.subplots(figsize=(7.5, 4.5))
ax.plot(theil["year"], theil["theil"], marker="o")
ax.set_title("Between-Country Theil Index Over Time")
ax.set_xlabel("Year")
ax.set_ylabel("Theil Index")
fig.tight_layout()
fig.savefig(FIG_DIR / "fig_C2_theil_over_time.png", dpi=220)
plt.close(fig)

# fig_E3_training_emissions_scenarios.png
emissions_df = pd.DataFrame(
    {
        "scenario": ["Small", "Medium", "Large"],
        "tco2": [85, 420, 1280],
    }
)
fig, ax = plt.subplots(figsize=(6.8, 4.2))
ax.bar(emissions_df["scenario"], emissions_df["tco2"], color=["#8fbfd1", "#5a9fbf", "#2c6f91"])
ax.set_title("Training Emissions Scenarios")
ax.set_ylabel("tCO2")
fig.tight_layout()
fig.savefig(FIG_DIR / "fig_E3_training_emissions_scenarios.png", dpi=220)
plt.close(fig)

# fig_F2_gdp_scenarios.png
agg = panel.groupby("year", as_index=False)["gdp_trillions_usd"].sum()
base = agg["gdp_trillions_usd"]
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(agg["year"], base * 0.985, label="Cautious diffusion")
ax.plot(agg["year"], base, label="Baseline")
ax.plot(agg["year"], base * 1.03, label="Optimistic diffusion")
ax.set_title("Aggregate GDP Scenarios")
ax.set_xlabel("Year")
ax.set_ylabel("Trillions USD")
ax.legend()
fig.tight_layout()
fig.savefig(FIG_DIR / "fig_F2_gdp_scenarios.png", dpi=220)
plt.close(fig)

# fig_F2_dc_co2_scenarios.png
co2 = panel.groupby("year", as_index=False)["data_center_tco2"].sum()
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(co2["year"], co2["data_center_tco2"] * 1.15, label="Concentration shock")
ax.plot(co2["year"], co2["data_center_tco2"], label="Baseline")
ax.plot(co2["year"], co2["data_center_tco2"] * 0.78, label="Efficiency policy")
ax.set_title("Data Center CO2 Scenarios")
ax.set_xlabel("Year")
ax.set_ylabel("tCO2")
ax.legend()
fig.tight_layout()
fig.savefig(FIG_DIR / "fig_F2_dc_co2_scenarios.png", dpi=220)
plt.close(fig)

# Table fragments
summary = panel.groupby("year", as_index=False).agg(
    avg_adoption=("ai_adoption_index", "mean"),
    avg_gini=("gini", "mean"),
    total_gdp_t=("gdp_trillions_usd", "sum"),
    total_dc_tco2=("data_center_tco2", "sum"),
)
summary.round(4).to_latex(TAB_DIR / "macro_summary.tex", index=False)

concentration = pd.DataFrame(
    {
        "market": ["Cloud", "GPU Accelerators", "Advanced Foundry"],
        "hhi": [3020, 4180, 5100],
        "interpretation": ["High", "High", "High"],
    }
)
concentration.to_latex(TAB_DIR / "concentration_metrics.tex", index=False)

emissions_df.to_latex(TAB_DIR / "emissions_scenarios.tex", index=False)

print("Generated dataset, figures, and table fragments in code/data and code/outputs.")
