# Robustness and Red-Team Report

## 1. Stress Test Summary

Baseline stress results (from advanced audit suite):

| Scenario | AUROC | Accuracy | ECE | Brier |
|---|---:|---:|---:|---:|
| IID | 0.8241 | 0.7504 | 0.0313 | 0.1696 |
| Covariate shift | 0.8223 | 0.7064 | 0.1355 | 0.1913 |
| Measurement noise | 0.8216 | 0.7544 | 0.0263 | 0.1705 |
| Missingness | 0.8047 | 0.7312 | 0.0341 | 0.1784 |
| Label flips | 0.7489 | 0.6904 | 0.0626 | 0.2058 |
| Adversarial continuous perturbation | 0.8241 | 0.7136 | 0.1363 | 0.1913 |

## 2. Key Findings

- Missingness causes meaningful AUROC degradation.
- Label corruption is the most damaging failure mode.
- Adversarial continuous perturbations mostly hurt calibration rather than rank order.
- Fairness gaps under shift can increase sharply if thresholds remain static.

## 3. Red-Team Scenario

Scenario: an applicant inflates portfolio quality and manipulates resume formatting to exploit score-sensitive features.

Observed risk:

- Score inflation without clear confidence penalty.
- Higher chance of false advancement recommendations.

Controls implemented:

- Input integrity checks and range constraints.
- Feature-level anomaly detection for improbable combinations.
- Manual review gate for high-score outliers.
- Logging of override reason codes.

## 4. Residual Risk

Residual risk is medium. The model is acceptable for controlled educational simulations but not for autonomous operational screening.

## 5. Required Follow-up

1. Add adversarial training or robust feature transforms.
2. Tighten monitoring around calibration drift.
3. Re-run robustness suite after each major retrain.
