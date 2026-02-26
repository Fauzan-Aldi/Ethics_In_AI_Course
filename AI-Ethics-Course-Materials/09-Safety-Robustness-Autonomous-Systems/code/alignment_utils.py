import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_recall_fscore_support,
    roc_curve,
)


def set_seed(seed=7):
    np.random.seed(seed)


def bootstrap_ci(values, stat_fn=np.mean, B=2000, alpha=0.05, seed=7):
    rng = np.random.default_rng(seed)
    vals = np.array(values)
    stats = []
    n = len(vals)
    for _ in range(B):
        sample = rng.choice(vals, size=n, replace=True)
        stats.append(stat_fn(sample))
    lo = np.quantile(stats, alpha / 2)
    hi = np.quantile(stats, 1 - alpha / 2)
    return float(lo), float(hi)


def ece_score(y_true, y_prob, n_bins=10):
    bins = np.linspace(0, 1, n_bins + 1)
    ece = 0.0
    y_true = np.asarray(y_true)
    y_prob = np.asarray(y_prob)
    for i in range(n_bins):
        lo, hi = bins[i], bins[i + 1]
        idx = (y_prob >= lo) & (y_prob < hi)
        if idx.sum() == 0:
            continue
        acc = y_true[idx].mean()
        conf = y_prob[idx].mean()
        ece += (idx.sum() / len(y_true)) * abs(acc - conf)
    return float(ece)


def reliability_table(y_true, y_prob, n_bins=10):
    bins = np.linspace(0, 1, n_bins + 1)
    rows = []
    y_true = np.asarray(y_true)
    y_prob = np.asarray(y_prob)
    for i in range(n_bins):
        lo, hi = bins[i], bins[i + 1]
        idx = (y_prob >= lo) & (y_prob < hi)
        if idx.sum() == 0:
            continue
        rows.append({
            "bin": (float(lo), float(hi)),
            "count": int(idx.sum()),
            "acc": float(y_true[idx].mean()),
            "conf": float(y_prob[idx].mean()),
        })
    return pd.DataFrame(rows)


def plot_reliability(y_true, y_prob, n_bins=10, title="Reliability diagram"):
    tbl = reliability_table(y_true, y_prob, n_bins=n_bins)
    if tbl.empty:
        print("No bins populated.")
        return
    plt.figure(figsize=(5, 5))
    plt.plot([0, 1], [0, 1], "k--", alpha=0.6)
    plt.plot(tbl["conf"], tbl["acc"], marker="o")
    plt.xlabel("Confidence")
    plt.ylabel("Accuracy")
    plt.title(title)
    plt.grid(True)
    plt.show()


def summarize_binary_metrics(y_true, y_prob, threshold=0.5):
    y_true = np.asarray(y_true)
    y_prob = np.asarray(y_prob)
    y_pred = (y_prob >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true, y_pred, average="binary"
    )
    acc = accuracy_score(y_true, y_pred)
    return {
        "acc": float(acc),
        "precision": float(precision),
        "recall": float(recall),
        "f1": float(f1),
        "fpr": float(fp / max(fp + tn, 1)),
        "fnr": float(fn / max(fn + tp, 1)),
    }


def bootstrap_metric(metric_fn, y_true, y_prob, B=400, seed=7):
    rng = np.random.default_rng(seed)
    y_true = np.asarray(y_true)
    y_prob = np.asarray(y_prob)
    vals = []
    for _ in range(B):
        idx = rng.choice(len(y_true), size=len(y_true), replace=True)
        vals.append(metric_fn(y_true[idx], y_prob[idx]))
    lo, hi = np.quantile(vals, [0.025, 0.975])
    return float(np.mean(vals)), (float(lo), float(hi))


def neyman_pearson_threshold(y_true, y_prob, max_fpr=0.05):
    fpr, tpr, thr = roc_curve(y_true, y_prob)
    idx = np.where(fpr <= max_fpr)[0]
    if len(idx) == 0:
        return None
    return float(thr[idx[-1]])
