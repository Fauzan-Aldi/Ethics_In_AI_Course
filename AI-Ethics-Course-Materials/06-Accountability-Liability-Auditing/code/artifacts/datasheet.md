# Dataset Datasheet — FairHire (Synthetic)

**System ID:** FairHire
**Model version:** v1.0.0
**Run ID:** 40eeba81
**Generated at (UTC):** 2026-02-20T22:10:54.943924Z

## Motivation
- Why was this dataset created?
- What decision context does it represent?

## Composition
- Number of records: 8000
- Features: group, years_exp, test_score, edu_level, gap_months
- Label: hired (0/1)

## Feature definitions
- **group:** Protected attribute (A/B) used *only* for auditing and fairness evaluation.
- **years_exp:** Years of relevant experience (0–20).
- **test_score:** Pre-employment assessment score (0–100).
- **edu_level:** Ordinal education level (0–3).
- **gap_months:** Employment gap in months (0–24).

## Collection process (simulated)
- Describe how data would be collected in reality (applications, tests, interviews).
- Note that this dataset is **synthetic**, generated to mimic historical label bias.

## Preprocessing
- Any cleaning, encoding, scaling choices.

## Uses
- Intended use and recommended uses.
- Out-of-scope uses.

## Distribution
- Group proportions and hire rates.

## Known limitations & risks
- Historical bias in labels.
- Proxy features correlated with group.
- Non-representative sampling / distribution shift risk.

## Privacy & legal notes
- How personal data would be handled (UK GDPR / GDPR / PIPL style controls).

## Contact / ownership
- Owner: (fill)
