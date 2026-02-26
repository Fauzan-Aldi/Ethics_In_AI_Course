from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    auc,
    brier_score_loss,
    log_loss,
    precision_recall_curve,
    roc_auc_score,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.ensemble import RandomForestClassifier

try:
    import xgboost as xgb
except Exception:  # pragma: no cover - optional dependency
    xgb = None

from scipy.stats import spearmanr


SEED = 1337


@dataclass
class DatasetBundle:
    name: str
    X_train: np.ndarray
    X_test: np.ndarray
    y_train: np.ndarray
    y_test: np.ndarray
    feature_names: List[str]
    task: str  # "clf" or "reg"


@dataclass
class ModelBundle:
    name: str
    model: object
    predict_proba_fn: Callable[[np.ndarray], np.ndarray]  # p(y=1) for clf, preds for reg
    fit_fn: Callable[[np.ndarray, np.ndarray], object]
    task: str


def seed_everything(seed: int = SEED) -> None:
    random.seed(seed)
    np.random.seed(seed)


def ensure_2d(X: np.ndarray) -> np.ndarray:
    X = np.asarray(X)
    if X.ndim == 1:
        X = X.reshape(1, -1)
    return X


def expected_calibration_error(y_true: np.ndarray, proba: np.ndarray, n_bins: int = 10) -> float:
    y_true = np.asarray(y_true)
    proba = np.asarray(proba)
    bins = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    for i in range(n_bins):
        lo, hi = bins[i], bins[i + 1]
        mask = (proba >= lo) & (proba < hi)
        if not np.any(mask):
            continue
        acc = float(np.mean(y_true[mask] == (proba[mask] >= 0.5)))
        conf = float(np.mean(proba[mask]))
        ece += (np.sum(mask) / len(y_true)) * abs(acc - conf)
    return float(ece)


def eval_clf(y_true: np.ndarray, proba_pos: np.ndarray) -> Dict[str, float]:
    y_true = np.asarray(y_true)
    proba_pos = np.asarray(proba_pos)
    y_pred = (proba_pos >= 0.5).astype(int)
    out = {
        "acc": float(accuracy_score(y_true, y_pred)),
        "auc": float("nan"),
        "auprc": float("nan"),
        "logloss": float("nan"),
        "brier": float("nan"),
        "ece": float("nan"),
    }
    try:
        out["auc"] = float(roc_auc_score(y_true, proba_pos))
    except Exception:
        pass
    try:
        prec, rec, _ = precision_recall_curve(y_true, proba_pos)
        out["auprc"] = float(auc(rec, prec))
    except Exception:
        pass
    try:
        out["logloss"] = float(
            log_loss(y_true, np.vstack([1 - proba_pos, proba_pos]).T, labels=[0, 1])
        )
    except Exception:
        pass
    try:
        out["brier"] = float(brier_score_loss(y_true, proba_pos))
    except Exception:
        pass
    try:
        out["ece"] = float(expected_calibration_error(y_true, proba_pos, n_bins=10))
    except Exception:
        pass
    return out


def train_logreg(dataset: DatasetBundle) -> ModelBundle:
    pipe = Pipeline(
        [
            ("scaler", StandardScaler()),
            ("clf", LogisticRegression(max_iter=5000, solver="lbfgs")),
        ]
    )

    def fit_fn(X, y):
        pipe.fit(X, y)
        return pipe

    def pred_fn(X):
        return pipe.predict_proba(X)[:, 1]

    return ModelBundle("logreg", pipe, pred_fn, fit_fn, "clf")


def train_rf(dataset: DatasetBundle) -> ModelBundle:
    model = RandomForestClassifier(
        n_estimators=400, random_state=SEED, min_samples_leaf=2, n_jobs=-1
    )

    def fit_fn(X, y):
        model.fit(X, y)
        return model

    def pred_fn(X):
        return model.predict_proba(X)[:, 1]

    return ModelBundle("rf", model, pred_fn, fit_fn, "clf")


def train_xgb(dataset: DatasetBundle) -> ModelBundle:
    if xgb is None:
        raise ImportError("xgboost is not installed. Install it or use another model.")

    model = xgb.XGBClassifier(
        n_estimators=600,
        max_depth=4,
        learning_rate=0.05,
        subsample=0.9,
        colsample_bytree=0.9,
        reg_lambda=1.0,
        random_state=SEED,
        n_jobs=-1,
        eval_metric="logloss",
    )

    def fit_fn(X, y):
        model.fit(X, y)
        return model

    def pred_fn(X):
        return model.predict_proba(X)[:, 1]

    return ModelBundle("xgb", model, pred_fn, fit_fn, "clf")


def baseline_vector(background: np.ndarray, method: str = "mean") -> np.ndarray:
    bg = np.asarray(background)
    if method == "median":
        return np.median(bg, axis=0)
    return np.mean(bg, axis=0)


def topk_indices(a: np.ndarray, k: int = 5) -> np.ndarray:
    return np.argsort(-np.abs(a))[:k]


def normalize_attrib(a: np.ndarray, mode: str = "abs_sum1") -> np.ndarray:
    a = np.asarray(a, dtype=float)
    if mode == "l2":
        denom = np.linalg.norm(a) + 1e-12
    elif mode == "abs_sum1":
        denom = np.sum(np.abs(a)) + 1e-12
    else:
        denom = 1.0
    return a / denom


def lime_local_surrogate(
    predict_fn: Callable[[np.ndarray], np.ndarray],
    x0: np.ndarray,
    background: np.ndarray,
    num_samples: int = 2000,
    kernel_width: float = 1.0,
    ridge_alpha: float = 1.0,
    seed: int = SEED,
) -> np.ndarray:
    rng = np.random.default_rng(seed)
    x0 = np.asarray(x0).reshape(1, -1)
    d = x0.shape[1]

    scale = np.std(background, axis=0) + 1e-8
    Z = x0 + rng.normal(0, 1.0, size=(num_samples, d)) * scale
    dist = np.linalg.norm((Z - x0) / scale, axis=1)
    weights = np.exp(-(dist**2) / (kernel_width**2))

    y = predict_fn(Z)
    Z_aug = np.hstack([np.ones((num_samples, 1)), Z])
    W = np.diag(weights)
    A = Z_aug.T @ W @ Z_aug
    b = Z_aug.T @ W @ y
    reg = np.diag([0.0] + [ridge_alpha] * d)
    coef = np.linalg.solve(A + reg, b)
    return coef[1:]


def mc_shapley(
    predict_fn: Callable[[np.ndarray], np.ndarray],
    x0: np.ndarray,
    background: np.ndarray,
    num_permutations: int = 200,
    seed: int = SEED,
) -> np.ndarray:
    rng = np.random.default_rng(seed)
    x0 = np.asarray(x0).reshape(1, -1)
    d = x0.shape[1]
    phi = np.zeros(d, dtype=float)

    bg = np.asarray(background)
    n_bg = bg.shape[0]

    for _ in range(num_permutations):
        perm = rng.permutation(d)
        base = bg[rng.integers(0, n_bg)].copy()
        x_curr = base.copy()
        prev_pred = float(predict_fn(x_curr.reshape(1, -1))[0])

        for feat in perm:
            x_curr[feat] = x0[0, feat]
            new_pred = float(predict_fn(x_curr.reshape(1, -1))[0])
            phi[feat] += (new_pred - prev_pred)
            prev_pred = new_pred

    phi /= num_permutations
    return phi


def deletion_insertion_curve(
    predict_fn: Callable[[np.ndarray], np.ndarray],
    x0: np.ndarray,
    attrib: np.ndarray,
    background: np.ndarray,
    steps: int = 20,
    mode: str = "deletion",
) -> Tuple[np.ndarray, np.ndarray]:
    x0 = np.asarray(x0).reshape(1, -1)
    d = x0.shape[1]
    order = np.argsort(-np.abs(attrib))
    baseline = baseline_vector(background)

    fracs = []
    preds = []
    for s in range(steps + 1):
        m = int(round((s / steps) * d))
        if mode == "deletion":
            x_mod = x0.copy()
            if m > 0:
                idx = order[:m]
                x_mod[0, idx] = baseline[idx]
        else:
            x_mod = baseline.copy().reshape(1, -1)
            if m > 0:
                idx = order[:m]
                x_mod[0, idx] = x0[0, idx]
        preds.append(float(predict_fn(x_mod)[0]))
        fracs.append(m / d)
    return np.asarray(fracs), np.asarray(preds)


def faithfulness_auc(fracs: np.ndarray, preds: np.ndarray) -> float:
    return float(np.trapz(preds, fracs))


def attribution_stability(a: np.ndarray, b: np.ndarray) -> Dict[str, float]:
    a = np.asarray(a)
    b = np.asarray(b)
    cos = float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))
    sp = float(spearmanr(np.abs(a), np.abs(b)).correlation)
    return {"cosine": cos, "spearman_abs": sp}


def bootstrap_attributions(
    expl_fn: Callable[[np.ndarray, np.ndarray], np.ndarray],
    x0: np.ndarray,
    background: np.ndarray,
    B: int = 20,
    frac_bg: float = 0.7,
    seed: int = SEED,
) -> Tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    bg = np.asarray(background)
    n = bg.shape[0]
    k = max(1, int(frac_bg * n))
    attrs = []
    for b in range(B):
        idx = rng.choice(n, size=k, replace=False)
        attrs.append(expl_fn(x0, bg[idx]))
    attrs = np.vstack(attrs)
    return attrs, np.mean(attrs, axis=0)


def build_feature_value_table(
    X: np.ndarray,
    feature_names: List[str],
    baseline: np.ndarray,
    instance_indices: List[int],
    prefix: str = "x",
) -> pd.DataFrame:
    data = {"feature": feature_names, "baseline": baseline}
    for j, idx in enumerate(instance_indices):
        data[f"{prefix}{j}"] = X[idx]
    return pd.DataFrame(data)


def build_attribution_table(
    expl_fn: Callable[[np.ndarray], np.ndarray],
    X: np.ndarray,
    feature_names: List[str],
    instance_indices: List[int],
    prefix: str = "x",
) -> pd.DataFrame:
    data = {"feature": feature_names}
    for j, idx in enumerate(instance_indices):
        data[f"{prefix}{j}"] = expl_fn(X[idx])
    return pd.DataFrame(data)
