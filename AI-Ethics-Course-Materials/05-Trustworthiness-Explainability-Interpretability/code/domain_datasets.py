from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple

import numpy as np

from sklearn.datasets import load_breast_cancer, load_digits, make_classification
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split

from xai_toolkit import DatasetBundle, SEED, seed_everything


@dataclass
class DomainDataset:
    bundle: DatasetBundle
    meta: Dict[str, str]


def _split_dataset(
    name: str,
    X: np.ndarray,
    y: np.ndarray,
    feature_names: List[str],
    task: str = "clf",
    test_size: float = 0.25,
    seed: int = SEED,
) -> DatasetBundle:
    stratify = y if task == "clf" else None
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=seed, stratify=stratify
    )
    return DatasetBundle(
        name=name,
        X_train=X_train,
        X_test=X_test,
        y_train=y_train,
        y_test=y_test,
        feature_names=feature_names,
        task=task,
    )


def load_health_breast_cancer(seed: int = SEED) -> DomainDataset:
    data = load_breast_cancer()
    X, y = data.data, data.target
    bundle = _split_dataset(
        "health_breast_cancer", X, y, list(data.feature_names), seed=seed
    )
    meta = {
        "domain": "health",
        "target": "malignant vs benign",
        "protocol": "Report AUROC/AUPRC, calibration (ECE), and subgroup checks if demographics exist.",
    }
    return DomainDataset(bundle=bundle, meta=meta)


def load_finance_credit(seed: int = SEED) -> DomainDataset:
    feature_names = [
        "income",
        "debt_ratio",
        "credit_util",
        "payment_history",
        "delinquencies",
        "loan_amount",
        "loan_term",
        "savings_balance",
        "employment_length",
        "age",
        "recent_inquiries",
        "open_accounts",
    ]
    X, y = make_classification(
        n_samples=3200,
        n_features=len(feature_names),
        n_informative=7,
        n_redundant=2,
        n_clusters_per_class=2,
        weights=[0.7, 0.3],
        class_sep=1.2,
        random_state=seed,
    )
    bundle = _split_dataset("finance_credit", X, y, feature_names, seed=seed)
    meta = {
        "domain": "finance",
        "target": "default risk",
        "protocol": "Report AUROC/AUPRC, calibration (ECE), and adverse impact by protected attributes.",
    }
    return DomainDataset(bundle=bundle, meta=meta)


def load_nlp_toy(seed: int = SEED) -> DomainDataset:
    texts = [
        "the doctor explained the diagnosis clearly",
        "patient reports severe pain and dizziness",
        "treatment improved symptoms significantly",
        "follow up shows stable recovery",
        "late payment on the credit account",
        "missed two minimum payments last month",
        "high balance and low income ratio",
        "loan application rejected due to risk",
        "the movie was engaging and uplifting",
        "an excellent performance by the cast",
        "plot was weak and unconvincing",
        "sound design felt noisy and distracting",
        "the device overheated after two hours",
        "battery life exceeded expectations",
        "customer support resolved the issue",
        "delayed shipping caused frustration",
        "natural language models can be brittle",
        "the summary omitted key information",
        "model output was helpful and accurate",
        "explanation lacked specific evidence",
    ]
    labels = np.array(
        [
            1, 1, 1, 1, 0, 0, 0, 0,
            1, 1, 0, 0, 0, 1, 1, 0,
            0, 0, 1, 0,
        ],
        dtype=int,
    )
    vec = CountVectorizer(max_features=40, stop_words="english")
    X = vec.fit_transform(texts).toarray()
    feature_names = list(vec.get_feature_names_out())
    bundle = _split_dataset("nlp_toy", X, labels, feature_names, seed=seed)
    meta = {
        "domain": "nlp",
        "target": "positive vs negative sentiment",
        "protocol": "Use calibration + counterfactual perturbations; check spurious tokens.",
    }
    return DomainDataset(bundle=bundle, meta=meta)


def load_vision_digits(positive_digit: int = 3, seed: int = SEED) -> DomainDataset:
    data = load_digits()
    X = data.data
    y = (data.target == positive_digit).astype(int)
    feature_names = [f"px_{i}" for i in range(X.shape[1])]
    bundle = _split_dataset(
        f"vision_digits_{positive_digit}_vs_rest", X, y, feature_names, seed=seed
    )
    meta = {
        "domain": "vision",
        "target": f"digit {positive_digit} vs rest",
        "protocol": "Use deletion/insertion tests and sanity checks (randomization).",
    }
    return DomainDataset(bundle=bundle, meta=meta)


def load_speech_synthetic(seed: int = SEED) -> DomainDataset:
    feature_names = (
        [f"mfcc_{i}" for i in range(1, 14)]
        + ["pitch", "energy", "zcr", "spectral_centroid", "spectral_rolloff", "chroma_1", "chroma_2"]
    )
    X, y = make_classification(
        n_samples=2800,
        n_features=len(feature_names),
        n_informative=8,
        n_redundant=3,
        n_clusters_per_class=2,
        weights=[0.6, 0.4],
        class_sep=1.1,
        random_state=seed,
    )
    bundle = _split_dataset("speech_synthetic", X, y, feature_names, seed=seed)
    meta = {
        "domain": "speech",
        "target": "keyword present",
        "protocol": "Evaluate under noise augmentation and microphone shift.",
    }
    return DomainDataset(bundle=bundle, meta=meta)


def load_recommender_synthetic(seed: int = SEED) -> DomainDataset:
    feature_names = [
        "user_age",
        "user_tenure",
        "user_activity",
        "item_price",
        "item_popularity",
        "item_novelty",
        "context_hour",
        "context_device_mobile",
        "context_session_depth",
        "history_ctr",
        "history_purchase_rate",
        "rank_position",
    ]
    X, y = make_classification(
        n_samples=3500,
        n_features=len(feature_names),
        n_informative=7,
        n_redundant=2,
        weights=[0.65, 0.35],
        class_sep=1.15,
        random_state=seed,
    )
    bundle = _split_dataset("recommender_synthetic", X, y, feature_names, seed=seed)
    meta = {
        "domain": "recommender",
        "target": "click / purchase",
        "protocol": "Report uplift/CTR metrics and check position bias effects.",
    }
    return DomainDataset(bundle=bundle, meta=meta)


def load_cybersecurity_synthetic(seed: int = SEED) -> DomainDataset:
    feature_names = [
        "duration",
        "bytes_in",
        "bytes_out",
        "pkt_rate",
        "failed_logins",
        "src_port",
        "dst_port",
        "protocol_tcp",
        "protocol_udp",
        "flag_syn",
        "flag_rst",
        "geo_distance",
    ]
    X, y = make_classification(
        n_samples=3200,
        n_features=len(feature_names),
        n_informative=7,
        n_redundant=2,
        weights=[0.8, 0.2],
        class_sep=1.25,
        random_state=seed,
    )
    bundle = _split_dataset("cybersecurity_synthetic", X, y, feature_names, seed=seed)
    meta = {
        "domain": "cybersecurity",
        "target": "malicious vs benign traffic",
        "protocol": "Use PR-AUC, low-FPR recall, and evaluate drift over time windows.",
    }
    return DomainDataset(bundle=bundle, meta=meta)


def load_robotics_synthetic(seed: int = SEED) -> DomainDataset:
    feature_names = [
        "joint_torque_1",
        "joint_torque_2",
        "joint_torque_3",
        "joint_torque_4",
        "joint_torque_5",
        "joint_torque_6",
        "imu_accel_x",
        "imu_accel_y",
        "imu_accel_z",
        "imu_gyro_x",
        "imu_gyro_y",
        "imu_gyro_z",
    ]
    X, y = make_classification(
        n_samples=3000,
        n_features=len(feature_names),
        n_informative=7,
        n_redundant=2,
        weights=[0.7, 0.3],
        class_sep=1.1,
        random_state=seed,
    )
    bundle = _split_dataset("robotics_synthetic", X, y, feature_names, seed=seed)
    meta = {
        "domain": "robotics",
        "target": "failure vs normal operation",
        "protocol": "Emphasize latency, safety margins, and intervention-based tests.",
    }
    return DomainDataset(bundle=bundle, meta=meta)


def list_domains() -> List[str]:
    return [
        "health",
        "finance",
        "nlp",
        "vision",
        "speech",
        "recommender",
        "cybersecurity",
        "robotics",
    ]


def load_domain_dataset(domain: str, seed: int = SEED) -> DomainDataset:
    seed_everything(seed)
    key = domain.strip().lower()
    if key == "health":
        return load_health_breast_cancer(seed=seed)
    if key == "finance":
        return load_finance_credit(seed=seed)
    if key == "nlp":
        return load_nlp_toy(seed=seed)
    if key == "vision":
        return load_vision_digits(seed=seed)
    if key == "speech":
        return load_speech_synthetic(seed=seed)
    if key == "recommender":
        return load_recommender_synthetic(seed=seed)
    if key == "cybersecurity":
        return load_cybersecurity_synthetic(seed=seed)
    if key == "robotics":
        return load_robotics_synthetic(seed=seed)
    raise ValueError(f"Unknown domain: {domain}")
