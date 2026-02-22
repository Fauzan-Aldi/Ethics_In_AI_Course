# Model Card — High-Impact Decision Model (Research Notebook)

## Model details
- Model type: Logistic Regression (baseline)
- Intended use: decision support (NOT fully automated)
- Protected attribute used for audit: A (binary)

## Data
- Synthetic SCM-based dataset (replaceable with real data)
- Features: x1, x2, x3, x4, edu, sector
- Target: y

## Performance (test, iid)
| split   |    n |    AUROC |    AUPRC |      Acc |       F1 |    Brier |       ECE | Worst?   |
|:--------|-----:|---------:|---------:|---------:|---------:|---------:|----------:|:---------|
| overall | 1250 | 0.824091 | 0.779138 | 0.7504   | 0.715328 | 0.169557 | 0.0313293 | nan      |
| A=0     |  726 | 0.824015 | 0.782234 | 0.750689 | 0.728636 | 0.171358 | 0.0428021 |          |
| A=1     |  524 | 0.824212 | 0.777418 | 0.75     | 0.694639 | 0.167063 | 0.0634508 |          |

## Fairness (test, iid; threshold=0.5)
- DP gap (P(Ŷ=1|A=1) - P(Ŷ=1|A=0)): -0.026
- EO gap (TPR1 - TPR0): 0.004
- Avg odds gap: 0.009

## Stress testing
See `stress_suite.csv` for scenario-wise performance, fairness, and calibration.

## Monitoring
See `monitoring.csv` for drift metrics and worst-group AUROC over time.

## Limitations
- Synthetic data; real-world dataset may include unmodeled harms.
- EO thresholding may introduce other tradeoffs (e.g., PPV).
- This notebook demonstrates methods; legal compliance requires jurisdiction-specific counsel.
