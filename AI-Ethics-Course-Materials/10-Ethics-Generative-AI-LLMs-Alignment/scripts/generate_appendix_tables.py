import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "code" / "outputs" / "tables"
OUT_DIR.mkdir(parents=True, exist_ok=True)

random.seed(42)


def latex_escape(text: str) -> str:
    return (
        text.replace("\\", "\\textbackslash{}")
        .replace("_", "\\_")
        .replace("%", "\\%")
        .replace("&", "\\&")
    )


def write_longtable(path: Path, headers, rows, caption, label, colspec):
    lines = []
    lines.append(f"\\begin{{longtable}}{{{colspec}}}")
    lines.append(f"\\caption{{{caption}}}\\\\")
    lines.append("\\toprule")
    lines.append(" & ".join([f"\\textbf{{{latex_escape(h)}}}" for h in headers]) + " \\\\")
    lines.append("\\midrule")
    lines.append("\\endfirsthead")
    lines.append("\\toprule")
    lines.append(" & ".join([f"\\textbf{{{latex_escape(h)}}}" for h in headers]) + " \\\\")
    lines.append("\\midrule")
    lines.append("\\endhead")
    lines.append("\\midrule")
    lines.append("\\multicolumn{" + str(len(headers)) + "}{r}{\\textit{Continued on next page}}\\\\")
    lines.append("\\endfoot")
    lines.append("\\bottomrule")
    lines.append("\\endlastfoot")
    for row in rows:
        lines.append(" & ".join(row) + " \\\\")
    lines.append("\\end{longtable}")
    path.write_text("\n".join(lines) + "\n")


# Appendix E: Simulation runs
headers = ["Run", "Scenario", "Retraining", "Low-carbon", "GDP (index)", "Gini", "CO2 (tCO2)", "Notes"]
rows = []
scenarios = ["optimistic", "cautious", "concentration_shock", "policy_mix"]
for i in range(1, 1001):
    scenario = random.choice(scenarios)
    retr = random.choice([0.0, 0.2, 0.5, 0.8])
    lc = random.choice([0.0, 0.3, 0.6, 1.0])
    gdp = 1.0 + random.uniform(-0.05, 0.25)
    gini = 0.30 + random.uniform(0.0, 0.20)
    co2 = 1.0 + random.uniform(-0.20, 0.50)
    note = random.choice([
        "baseline", "retraining-heavy", "low-carbon", "concentration risk", "mixed policy"
    ])
    rows.append([
        f"\\texttt{{RUN-{i:04d}}}",
        latex_escape(scenario),
        f"{retr:.1f}",
        f"{lc:.1f}",
        f"{gdp:.3f}",
        f"{gini:.3f}",
        f"{co2:.3f}",
        latex_escape(note),
    ])

write_longtable(
    OUT_DIR / "tab_simulation_runs.tex",
    headers,
    rows,
    "Synthetic scenario runs (1000 draws)",
    "tab:sim_runs",
    "p{1.5cm}p{2.6cm}p{1.6cm}p{1.8cm}p{2.0cm}p{1.4cm}p{2.2cm}p{3.2cm}",
)

# Appendix F: Policy catalog
headers = ["Domain", "Policy lever", "Mechanism", "Risk addressed", "Implementation note"]
rows = []
policy_domains = ["Labor", "Competition", "Environment", "Safety", "International", "Data", "Infrastructure"]
levers = ["training credits", "wage insurance", "interoperability rule", "procurement standard", "carbon reporting", "audit requirement", "benefit-sharing"]
mechanisms = ["incentive alignment", "risk reduction", "capacity building", "market correction", "transparency", "oversight"]
risks = ["inequality", "market power", "emissions", "misuse", "supply shock", "labor displacement"]
notes = ["pilot first", "phase-in", "targeted sector", "international coordination", "mandatory for frontier models"]
for i in range(200):
    rows.append([
        latex_escape(random.choice(policy_domains)),
        latex_escape(random.choice(levers)),
        latex_escape(random.choice(mechanisms)),
        latex_escape(random.choice(risks)),
        latex_escape(random.choice(notes)),
    ])

write_longtable(
    OUT_DIR / "tab_policy_catalog.tex",
    headers,
    rows,
    "Policy catalog (synthetic)",
    "tab:policy_catalog",
    "p{2.0cm}p{3.0cm}p{3.0cm}p{2.6cm}p{3.2cm}",
)

# Appendix G: Alignment evaluation catalog
headers = ["Eval ID", "Capability", "Risk", "Method", "Severity"]
rows = []
capabilities = ["language", "reasoning", "code", "vision", "tool use", "agents"]
risks = ["hallucination", "misuse", "privacy", "bias", "jailbreak", "model drift"]
methods = ["red-team", "benchmark", "adversarial", "audited deployment", "monitoring"]
severity = ["low", "medium", "high"]
for i in range(1, 201):
    rows.append([
        f"\\texttt{{EVAL-{i:03d}}}",
        latex_escape(random.choice(capabilities)),
        latex_escape(random.choice(risks)),
        latex_escape(random.choice(methods)),
        latex_escape(random.choice(severity)),
    ])

write_longtable(
    OUT_DIR / "tab_alignment_eval_catalog.tex",
    headers,
    rows,
    "Alignment evaluation catalog (synthetic)",
    "tab:eval_catalog",
    "p{2.0cm}p{2.5cm}p{2.5cm}p{3.0cm}p{2.0cm}",
)

# Appendix H: Literature matrix (placeholders)
headers = ["Ref ID", "Domain", "Method", "Key finding", "Strength"]
rows = []
methods = ["CGE", "task-based", "case study", "survey", "benchmark"]
findings = [
    "productivity gains", "labor displacement", "inequality risk", "compute concentration", "emissions growth",
    "governance gap", "safety limitation"
]
strengths = ["low", "medium", "high"]
for i in range(1, 201):
    rows.append([
        f"\\texttt{{TODO-REF-{i:03d}}}",
        latex_escape(random.choice(policy_domains)),
        latex_escape(random.choice(methods)),
        latex_escape(random.choice(findings)),
        latex_escape(random.choice(strengths)),
    ])

write_longtable(
    OUT_DIR / "tab_literature_matrix.tex",
    headers,
    rows,
    "Literature matrix (placeholders)",
    "tab:lit_matrix",
    "p{2.2cm}p{2.2cm}p{2.4cm}p{4.0cm}p{2.0cm}",
)

print("Appendix tables generated.")
