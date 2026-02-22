# Dataset Datasheet — FairHire (Synthetic)

**System ID:** FairHire
**Model version:** v1.0.0
**Run ID:** 714f9c01
**Generated at (UTC):** 2026-02-20T16:16:24.022496Z

## Motivation
Synthetic dataset to simulate hiring screening with historical label bias, for audit-ready accountability workflows.

## Composition
- Number of records: 8000
- Features: group, years_exp, test_score, edu_level, gap_months
- Label: hired (0/1)

## Distribution
- group A: n=5648, hire_rate=0.834
- group B: n=2352, hire_rate=0.792
