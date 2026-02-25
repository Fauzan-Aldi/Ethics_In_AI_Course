# Model Card

## Model Identification

- Model name: HiringAssist Baseline Classifier
- Model version: `0.1.0-20260222004600`
- Model type: Logistic Regression with preprocessing pipeline
- System ID: `HA-20260222-a26b56`

## Intended Use

Decision-support ranking for recruiter review in interview shortlisting simulations. Output must be interpreted as advisory only and must not be used as a sole basis for adverse employment action.

## Out of Scope

- Fully automated approval or rejection.
- Use on populations outside training assumptions.
- Use without fairness monitoring, appeal workflows, and logged human oversight.

## Users

- Primary: Recruiters and HR analysts.
- Secondary: Compliance, internal audit, and model risk teams.

## Training and Evaluation Data

- Dataset: HiringAssist Synthetic Applicants v1.
- Data hash: `1671ca2a6e8de8eca22cdee99f5ba845047bfebc1aea18e98f76c50698c95f47`.
- Protected attributes are used for auditing and governance, not direct decision logic.

## Performance Snapshot

| Metric | Value |
|---|---:|
| AUC | 0.588 |
| Average Precision | 0.709 |
| Brier Score | 0.2245 |
| Threshold used in artifact | 0.50 |

Subgroup highlights:

- Ethnicity proxy subgroup A has near-total positive rate (`0.999`) at threshold `0.50`.
- Ethnicity proxy subgroup C has materially lower positive rate (`0.944`).
- Age subgroup `45-54` shows weak discrimination performance (`AUC ~0.530`).

## Ethical Considerations

- Risk of disparate impact across protected groups.
- Automation bias if recruiters over-trust scores.
- Contestability requirements for rejected applicants.
- Documentation burden in high-impact domains.
- Potential mismatch between synthetic assumptions and real deployment.

## Limitations

- Moderate discrimination performance.
- High false positive rate at baseline threshold.
- Fairness metrics vary by subgroup size.
- No causal fairness guarantee.
- Synthetic labels may underrepresent real harms.
- Robustness under adversarial manipulation is limited.

## Human Oversight Requirements

- Human-in-the-loop is mandatory.
- Recruiter overrides require reason codes.
- Escalate low-confidence or borderline cases for second review.
- Weekly checks for override pattern drift.

## Warnings

- Do not use as final authority for hiring outcomes.
- Re-tune threshold and calibrate probabilities before any operational pilot.
- Suspend use if drift or fairness alert thresholds are exceeded.

## Contact

- AI Project Lead: `ai-lead@example.com`
- Responsible compliance mailbox: `compliance@example.com`
