# Dataset Datasheet

## 1. Dataset Identification

- Dataset name: HiringAssist Synthetic Applicants v1
- Dataset version: 1.0
- Owner: AI Ethics Course Team
- Created on: 2026-02-22

## 2. Motivation

This dataset was created for accountability-focused ML development in a high-impact hiring context. The objective is to evaluate governance workflows (risk classification, fairness analysis, monitoring, and incident response) without exposing real applicant personal data.

## 3. Composition

- Instances: 12,000 synthetic applicants
- Label: `label_advance` (0/1)
- Protected attributes used for audit only: `gender`, `age_band`, `eth_proxy`
- Train/validation/test split: 70/15/15 (`8400/1800/1800`)
- Approximate positive prevalence in test split: `0.643`

### Feature Schema

- Categorical: `gender`, `age_band`, `eth_proxy`, `education`, `job_family`
- Numeric: `years_exp`, `test_score`, `portfolio_score`, `gap_months`

## 4. Collection Process

Data is synthetically generated from controlled distributions representing plausible candidate profiles. A documented bias signal is injected in label generation to test whether the pipeline detects and mitigates discrimination risk. No real applicant records are used.

## 5. Preprocessing

- One-hot encoding for categorical features.
- Standard scaling for numeric features.
- Stratified split by target label.
- Input schema validation before model scoring.

## 6. Intended and Prohibited Uses

- Intended:
  - Educational model development and fairness auditing.
  - Demonstrating accountability artifacts for audits and compliance classes.
- Out of scope:
  - Direct use in live hiring decisions.
  - Benchmark claims against real-world populations.
- Prohibited:
  - Fully automated candidate rejection.
  - Reverse engineering protected attributes from outputs.

## 7. Biases and Limitations

- Synthetic distributions do not capture real labor market complexity.
- Protected groups are coarse proxies and not legally sufficient categories.
- Injected bias mechanism is simplified and not intersectionally complete.
- Label generation does not model recruiter workflow nuances.
- Threshold in baseline run causes very high predicted-positive rates.
- Small subgroup sizes (for example `nonbinary`) increase estimate variance.

## 8. Privacy and Security

Although synthetic, production-equivalent controls are assumed:

- Role-based access control.
- Encryption at rest and in transit.
- Logging with hashed input IDs.
- Data minimization for stored traces.
- Periodic access review and incident escalation.

## 9. Retention

- Core synthetic dataset and model evidence: 6 months.
- Audit-critical records (incidents, approvals, compliance mapping): 24 months.
- Longer retention only when required by jurisdictional legal hold.

## 10. Contact

- AI Project Lead: `ai-lead@example.com`
- Compliance Officer: `compliance@example.com`
