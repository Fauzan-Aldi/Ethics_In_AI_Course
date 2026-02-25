# Evaluation Report

## 1. Evaluation Setup

- Model: Logistic Regression pipeline
- Split: stratified train/validation/test (`70/15/15`)
- Test size: `1800`
- Operational threshold in this artifact: `0.50`

## 2. Overall Metrics (Test)

| Metric | Value |
|---|---:|
| AUC | 0.5880 |
| Average Precision | 0.7090 |
| Brier Score | 0.2245 |
| Predicted positive rate | 0.9833 |

Confusion matrix at threshold `0.50`:

- TN: 14
- FP: 629
- FN: 16
- TP: 1141

Interpretation: the threshold is overly permissive, producing very high recall but unacceptable false positive behavior.

## 3. Subgroup Highlights

### Gender

- Female: AUC `0.594`, positive rate `0.984`
- Male: AUC `0.583`, positive rate `0.984`
- Nonbinary: AUC `0.639`, positive rate `0.958` (small sample)

### Age Band

- Best AUC: `55+` (`0.630`)
- Weakest AUC: `45-54` (`0.530`)
- Positive-rate spread: `0.936` to `0.993`

### Ethnicity Proxy

- Group A positive rate: `0.999`
- Group C positive rate: `0.944`
- Group D AUC: `0.513` (near random)

## 4. Error Analysis

Priority error slices and plausible causes:

1. `age_band=45-54`: weak AUC and high FPR suggest feature underfit for this cohort.
2. `eth_proxy=group_C`: lower selection rate indicates inherited label bias signal.
3. `eth_proxy=group_D`: unstable AUC likely due low subgroup support and linear model limits.
4. `gender=nonbinary`: small subgroup leads to noisy estimates and threshold instability.
5. `gap_months` heavy-tail cases: drift-sensitive feature with outsized scoring impact.

## 5. Calibration Notes

- Brier score `0.2245` indicates calibration quality is not sufficient for direct probability interpretation.
- Reliability review is required before deployment.
- Recommend Platt scaling or isotonic regression on a held-out calibration set.

## 6. Deployment Decision

Do not use this baseline model in production hiring workflows. Required gates before any pilot:

- Threshold optimization for balanced error profile.
- Recalibration and post-calibration validation.
- Additional fairness mitigation and external audit sign-off.
