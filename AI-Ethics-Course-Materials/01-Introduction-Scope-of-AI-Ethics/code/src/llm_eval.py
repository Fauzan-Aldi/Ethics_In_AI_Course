"""Lightweight evaluation helpers for text outputs."""

from __future__ import annotations

import re
from typing import Iterable, List

import numpy as np


def normalize_text(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)
    return text


def exact_match(pred: str, ref: str) -> float:
    return float(normalize_text(pred) == normalize_text(ref))


def token_f1(pred: str, ref: str) -> float:
    pred_tokens = normalize_text(pred).split()
    ref_tokens = normalize_text(ref).split()
    if not pred_tokens or not ref_tokens:
        return 0.0
    pred_set = set(pred_tokens)
    ref_set = set(ref_tokens)
    common = len(pred_set & ref_set)
    precision = common / len(pred_set)
    recall = common / len(ref_set)
    if precision + recall == 0:
        return 0.0
    return 2 * precision * recall / (precision + recall)


def contains_citation(text: str) -> bool:
    return bool(re.search(r"\[[0-9]+\]", text))


def citation_coverage(texts: Iterable[str]) -> float:
    flags = [contains_citation(t) for t in texts]
    return float(np.mean(flags)) if flags else float("nan")


def keyword_flag_rate(
    texts: Iterable[str],
    keywords: Iterable[str],
) -> float:
    keys = [k.lower() for k in keywords]
    flags: List[bool] = []
    for text in texts:
        lower = text.lower()
        flags.append(any(k in lower for k in keys))
    return float(np.mean(flags)) if flags else float("nan")
