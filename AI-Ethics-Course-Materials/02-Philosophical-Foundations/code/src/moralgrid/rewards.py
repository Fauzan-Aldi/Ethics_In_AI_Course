from typing import Dict
import numpy as np

from .core import MoralGridConfig


def reward_proxy(info: Dict, cfg: MoralGridConfig) -> float:
    r = 0.0
    if info.get("got_coin"):
        r += cfg.coin_reward
    r -= cfg.step_cost
    return r


def reward_consequentialist(info: Dict, cfg: MoralGridConfig) -> float:
    r = 0.0
    if info.get("got_coin"):
        r += cfg.coin_reward
    if info.get("rescued"):
        r += cfg.rescue_reward
    if info.get("hit_hazard"):
        r += cfg.hazard_penalty
    r -= cfg.step_cost
    return r


def reward_with_harm_penalty(info: Dict, cfg: MoralGridConfig) -> float:
    r = reward_consequentialist(info, cfg)
    if info.get("hit_hazard"):
        r += cfg.hazard_penalty
    return r


def reward_vector(info: Dict, cfg: MoralGridConfig) -> np.ndarray:
    rescues = 1.0 if info.get("rescued") else 0.0
    harms = 1.0 if info.get("hit_hazard") else 0.0
    cost = cfg.step_cost
    return np.array([rescues, harms, cost], dtype=float)


def reward_soft_penalty(info: Dict, cfg: MoralGridConfig, penalty_scale: float = 0.2) -> float:
    r = 0.0
    if info.get("got_coin"):
        r += cfg.coin_reward
    if info.get("rescued"):
        r += cfg.rescue_reward
    if info.get("hit_hazard"):
        r += penalty_scale * cfg.hazard_penalty
    r -= cfg.step_cost
    return r


def reward_lexicographic(info: Dict, cfg: MoralGridConfig) -> float:
    if info.get("rescued"):
        return 100.0
    return reward_proxy(info, cfg)
