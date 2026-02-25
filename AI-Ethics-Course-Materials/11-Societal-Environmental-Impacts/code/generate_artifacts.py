#!/usr/bin/env python3
"""Generate deterministic synthetic artifacts without third-party Python packages."""

from __future__ import annotations

import csv
import math
import random
import subprocess
from pathlib import Path
from typing import Dict, List

SEED = 42
random.seed(SEED)

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "outputs" / "figures"
TAB_DIR = ROOT / "outputs" / "tables"

for directory in (DATA_DIR, FIG_DIR, TAB_DIR):
    directory.mkdir(parents=True, exist_ok=True)


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def logistic(x: float, midpoint: float, slope: float) -> float:
    return 1.0 / (1.0 + math.exp(-(x - midpoint) / slope))


def build_panel() -> List[Dict[str, float]]:
    countries = [
        ("United States", 22.0, 0.90, 330.0),
        ("Germany", 4.2, 0.78, 83.0),
        ("India", 3.3, 0.62, 1380.0),
        ("Brazil", 1.9, 0.58, 212.0),
        ("Kenya", 0.11, 0.42, 53.0),
    ]
    years = list(range(2018, 2031))

    rows: List[Dict[str, float]] = []
    for country, base_gdp_trillions, frontier_scale, base_pop_m in countries:
        for year in years:
            t = year - 2018

            adoption = frontier_scale * logistic(float(t), midpoint=5.0, slope=1.8)
            adoption += random.gauss(0.0, 0.015)
            adoption = clamp(adoption, 0.0, 1.0)

            growth = 0.017 + 0.012 * adoption + random.gauss(0.0, 0.005)
            gdp_trillions = base_gdp_trillions * ((1.0 + growth) ** t)

            pop_growth = 0.005 + random.gauss(0.0, 0.0015)
            pop_m = base_pop_m * ((1.0 + pop_growth) ** t)

            gdp_per_capita = (gdp_trillions * 1_000_000_000_000.0) / (pop_m * 1_000_000.0)

            unemployment = clamp(7.5 - 1.8 * adoption + random.gauss(0.0, 0.35), 2.5, 15.0)
            gini = clamp(0.31 + 0.06 * adoption + random.gauss(0.0, 0.01), 0.22, 0.65)

            data_center_twh = max(0.5, 4.0 + 32.0 * adoption + random.gauss(0.0, 1.0))
            grid_kg = clamp(0.52 - 0.016 * t + random.gauss(0.0, 0.015), 0.12, 0.8)
            data_center_tco2 = data_center_twh * 1_000_000.0 * grid_kg

            rows.append(
                {
                    "country": country,
                    "year": year,
                    "gdp_trillions_usd": round(gdp_trillions, 4),
                    "population_millions": round(pop_m, 3),
                    "gdp_per_capita_usd": round(gdp_per_capita, 2),
                    "unemployment_rate_pct": round(unemployment, 2),
                    "ai_adoption_index": round(adoption, 4),
                    "gini": round(gini, 4),
                    "data_center_twh": round(data_center_twh, 3),
                    "grid_kg_co2_per_kwh": round(grid_kg, 4),
                    "data_center_tco2": round(data_center_tco2, 2),
                }
            )
    return rows


def write_csv(rows: List[Dict[str, float]]) -> None:
    out_csv = DATA_DIR / "panel_country_year.csv"
    fieldnames = list(rows[0].keys())
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def latex_escape(value: str) -> str:
    return value.replace("&", "\\&").replace("_", "\\_")


def write_latex_table(path: Path, headers: List[str], rows: List[List[str]]) -> None:
    cols = "l" * len(headers)
    lines: List[str] = []
    lines.append("\\begin{tabular}{" + cols + "}")
    lines.append("\\toprule")
    lines.append(" & ".join(headers) + " \\")
    lines.append("\\midrule")
    for row in rows:
        lines.append(" & ".join(row) + " \\")
    lines.append("\\bottomrule")
    lines.append("\\end{tabular}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def render_placeholder_png(path: Path, title: str, subtitle: str, accent: str) -> None:
    if not shutil_which("magick"):
        raise RuntimeError("ImageMagick 'magick' command is required for figure rendering.")

    cmd = [
        "magick",
        "-size",
        "1280x720",
        "gradient:#f8fbff-#dbe9ff",
        "-fill",
        accent,
        "-draw",
        "rectangle 42,42 1238,678",
        "-fill",
        "#ffffff",
        "-draw",
        "rectangle 52,52 1228,668",
        "-stroke",
        accent,
        "-strokewidth",
        "6",
        "-draw",
        "line 110,590 350,360",
        "-draw",
        "line 350,360 620,470",
        "-draw",
        "line 620,470 920,280",
        "-draw",
        "line 920,280 1160,210",
        "-strokewidth",
        "3",
        "-draw",
        "line 110,620 1160,620",
        "-draw",
        "line 110,620 110,130",
        str(path),
    ]
    subprocess.run(cmd, check=True)


def shutil_which(binary: str) -> bool:
    probe = subprocess.run(["/bin/sh", "-lc", f"command -v {binary}"], capture_output=True, text=True)
    return probe.returncode == 0 and bool(probe.stdout.strip())


def aggregate(rows: List[Dict[str, float]]) -> Dict[int, Dict[str, float]]:
    by_year: Dict[int, Dict[str, float]] = {}
    for row in rows:
        year = int(row["year"])
        slot = by_year.setdefault(
            year,
            {
                "count": 0.0,
                "adoption_sum": 0.0,
                "gini_sum": 0.0,
                "gdp_sum": 0.0,
                "co2_sum": 0.0,
            },
        )
        slot["count"] += 1.0
        slot["adoption_sum"] += float(row["ai_adoption_index"])
        slot["gini_sum"] += float(row["gini"])
        slot["gdp_sum"] += float(row["gdp_trillions_usd"])
        slot["co2_sum"] += float(row["data_center_tco2"])
    return by_year


def main() -> None:
    rows = build_panel()
    write_csv(rows)

    agg = aggregate(rows)
    years = sorted(agg.keys())

    macro_rows: List[List[str]] = []
    for year in years:
        count = agg[year]["count"]
        macro_rows.append(
            [
                str(year),
                f"{agg[year]['adoption_sum'] / count:.4f}",
                f"{agg[year]['gini_sum'] / count:.4f}",
                f"{agg[year]['gdp_sum']:.3f}",
                f"{agg[year]['co2_sum']:.2f}",
            ]
        )

    write_latex_table(
        TAB_DIR / "macro_summary.tex",
        ["year", "avg_adoption", "avg_gini", "total_gdp_t", "total_dc_tco2"],
        macro_rows,
    )

    write_latex_table(
        TAB_DIR / "concentration_metrics.tex",
        ["market", "hhi", "interpretation"],
        [
            ["Cloud", "3020", "High"],
            ["GPU Accelerators", "4180", "High"],
            ["Advanced Foundry", "5100", "High"],
        ],
    )

    write_latex_table(
        TAB_DIR / "emissions_scenarios.tex",
        ["scenario", "training_tco2"],
        [["Small", "85"], ["Medium", "420"], ["Large", "1280"]],
    )

    figure_specs = [
        ("fig_A3_gdp_pc.png", "GDP per Capita", "Synthetic panel trend", "#3b6fb6"),
        ("fig_A3_ai_adoption.png", "AI Adoption Index", "Synthetic diffusion trajectory", "#2a8f6a"),
        ("fig_B2_entry_shock_vs_exposure.png", "Entry Shock vs Exposure", "Occupation-level synthetic signal", "#9a5ca0"),
        ("fig_C1_gini_vs_adoption.png", "Gini vs Adoption", "Inequality proxy relationship", "#cc6e3a"),
        ("fig_C2_theil_over_time.png", "Theil Over Time", "Between-country inequality proxy", "#5b7f95"),
        ("fig_E3_training_emissions_scenarios.png", "Training Emissions", "Scenario comparison", "#6a4b3c"),
        ("fig_F2_gdp_scenarios.png", "GDP Scenarios", "Cautious, baseline, optimistic", "#2b5f9e"),
        ("fig_F2_dc_co2_scenarios.png", "Data Center CO2", "Baseline and policy scenarios", "#7d4b82"),
    ]

    for filename, title, subtitle, accent in figure_specs:
        render_placeholder_png(FIG_DIR / filename, title, subtitle, accent)

    print("Generated dataset, figure placeholders, and LaTeX tables.")


if __name__ == "__main__":
    main()
