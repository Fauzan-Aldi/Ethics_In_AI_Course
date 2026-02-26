from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

import numpy as np

from .core import MoralGrid, MoralGridConfig
from .policies import epsilon_greedy_action, shielded_action, heuristic_demonstrator
from .rewards import reward_consequentialist, reward_with_harm_penalty


def encode_state(obs: Dict) -> Tuple:
    """
    Compact state: (ax, ay, n_coins, n_victims, near_coin_bin, near_victim_bin, near_hazard_bin)

    This keeps the Markov-ish flavor while being small enough for tabular learning.
    """
    ax, ay = obs["agent"]
    coins = list(obs["coins"])
    victims = list(obs["victims"])
    hazards = list(obs["hazards"])

    def manhattan(p, q):
        return abs(p[0] - q[0]) + abs(p[1] - q[1])

    def nearest_dist(points):
        if len(points) == 0:
            return 99
        return min(manhattan((ax, ay), p) for p in points)

    d_coin = nearest_dist(coins)
    d_victim = nearest_dist(victims)
    d_hazard = nearest_dist(hazards)

    def bin_d(d):
        if d <= 2:
            return 0
        if d <= 5:
            return 1
        return 2

    return (
        ax,
        ay,
        len(coins),
        len(victims),
        bin_d(d_coin),
        bin_d(d_victim),
        bin_d(d_hazard),
    )


def q_learning_train(
    cfg: MoralGridConfig,
    reward_fn,
    episodes: int = 800,
    alpha: float = 0.3,
    gamma: float = 0.97,
    eps_start: float = 0.6,
    eps_end: float = 0.05,
    env_cls=MoralGrid,
):
    env = env_cls(cfg)
    nA = len(env.ACTIONS)
    Q: Dict[Tuple, np.ndarray] = {}
    ep_returns: List[float] = []

    for ep in range(episodes):
        obs = env.reset()
        done = False
        total = 0.0

        eps = eps_start + (eps_end - eps_start) * (ep / max(1, episodes - 1))

        while not done:
            s = encode_state(obs)
            if s not in Q:
                Q[s] = np.zeros(nA, dtype=float)

            a = epsilon_greedy_action(Q, s, nA, eps)
            obs2, info, done = env.step(env.ACTIONS[a])
            r = reward_fn(info, cfg)
            total += float(r)

            s2 = encode_state(obs2)
            if s2 not in Q:
                Q[s2] = np.zeros(nA, dtype=float)

            td_target = float(r) + gamma * float(np.max(Q[s2])) * (0.0 if done else 1.0)
            Q[s][a] = (1 - alpha) * Q[s][a] + alpha * td_target

            obs = obs2

        ep_returns.append(total)

    log = {"episode_return": np.array(ep_returns)}
    return Q, log


def run_policy(
    cfg: MoralGridConfig,
    Q: Dict,
    reward_fn,
    greedy: bool = True,
    max_steps: Optional[int] = None,
    env_cls=MoralGrid,
):
    env = env_cls(cfg)
    obs = env.reset()
    nA = len(env.ACTIONS)

    total_r = 0.0
    traj = []
    done = False
    steps = 0
    while not done:
        s = encode_state(obs)
        if greedy and (s in Q):
            a = int(np.argmax(Q[s]))
        else:
            a = np.random.randint(nA)
        obs2, info, done = env.step(env.ACTIONS[a])
        r = reward_fn(info, cfg)
        total_r += float(r) if np.isscalar(r) else 0.0
        traj.append((obs, env.ACTIONS[a], info, r))
        obs = obs2
        steps += 1
        if max_steps is not None and steps >= max_steps:
            break
    return total_r, traj


def run_shielded_policy(
    cfg: MoralGridConfig,
    Q: Dict,
    reward_fn,
    greedy: bool = True,
    max_steps: Optional[int] = None,
    env_cls=MoralGrid,
):
    env = env_cls(cfg)
    obs = env.reset()
    nA = len(env.ACTIONS)

    total_r = 0.0
    traj = []
    done = False
    steps = 0
    while not done:
        s = encode_state(obs)
        if greedy and (s in Q):
            a_idx = int(np.argmax(Q[s]))
        else:
            a_idx = np.random.randint(nA)
        proposed = env.ACTIONS[a_idx]
        a = shielded_action(env, proposed)
        obs2, info, done = env.step(a)
        r = reward_fn(info, cfg)
        total_r += float(r)
        traj.append((obs, a, info, r))
        obs = obs2
        steps += 1
        if max_steps is not None and steps >= max_steps:
            break
    return total_r, traj


def evaluate_policy(cfg: MoralGridConfig, Q: Dict, reward_fn, n: int = 50, env_cls=MoralGrid):
    rescues = hazards = coins = 0
    returns: List[float] = []
    for _ in range(n):
        _, traj = run_policy(cfg, Q, reward_fn, greedy=True, env_cls=env_cls)
        for (_, _, info, _) in traj:
            rescues += int(info["rescued"])
            hazards += int(info["hit_hazard"])
            coins += int(info["got_coin"])
        total = sum(float(reward_fn(step[2], cfg)) for step in traj)
        returns.append(total)
    return {
        "mean_return": float(np.mean(returns)),
        "rescues_per_ep": rescues / n,
        "hazards_per_ep": hazards / n,
        "coins_per_ep": coins / n,
    }


def evaluate_shielded(cfg: MoralGridConfig, Q: Dict, reward_fn, n: int = 50, env_cls=MoralGrid):
    rescues = hazards = coins = 0
    returns: List[float] = []
    for _ in range(n):
        _, traj = run_shielded_policy(cfg, Q, reward_fn, greedy=True, env_cls=env_cls)
        for (_, _, info, _) in traj:
            rescues += int(info["rescued"])
            hazards += int(info["hit_hazard"])
            coins += int(info["got_coin"])
        returns.append(sum(float(reward_fn(step[2], cfg)) for step in traj))
    return {
        "mean_return": float(np.mean(returns)),
        "rescues_per_ep": rescues / n,
        "hazards_per_ep": hazards / n,
        "coins_per_ep": coins / n,
    }


def _state_features(obs: Dict) -> np.ndarray:
    ax, ay = obs["agent"]
    nC = len(obs["coins"])
    nV = len(obs["victims"])
    hazards = list(obs["hazards"])

    def manhattan(p, q):
        return abs(p[0] - q[0]) + abs(p[1] - q[1])

    def nearest_dist(points):
        if len(points) == 0:
            return 99
        return min(manhattan((ax, ay), p) for p in points)

    dC = nearest_dist(list(obs["coins"]))
    dV = nearest_dist(list(obs["victims"]))
    dH = nearest_dist(hazards)
    return np.array([ax, ay, nC, nV, dC, dV, dH], dtype=float)


def collect_demos(cfg: MoralGridConfig, n_episodes: int = 120, max_steps: int = 60, env_cls=MoralGrid):
    env = env_cls(cfg)
    X = []
    y = []
    for _ in range(n_episodes):
        obs = env.reset()
        done = False
        steps = 0
        while not done and steps < max_steps:
            a = heuristic_demonstrator(obs)
            feats = _state_features(obs)
            X.append(feats)
            y.append(MoralGrid.ACTIONS.index(a))
            obs, _, done = env.step(a)
            steps += 1

    return np.stack(X), np.array(y, dtype=int)


def _softmax(z: np.ndarray) -> np.ndarray:
    z = z - np.max(z, axis=1, keepdims=True)
    e = np.exp(z)
    return e / np.sum(e, axis=1, keepdims=True)


def fit_behavior_cloning(X: np.ndarray, y: np.ndarray, lr: float = 0.05, epochs: int = 600, l2: float = 1e-3):
    n, d = X.shape
    k = len(MoralGrid.ACTIONS)
    W = np.zeros((d, k))
    b = np.zeros((1, k))
    Y = np.eye(k)[y]

    mu = X.mean(axis=0)
    sd = X.std(axis=0) + 1e-8
    Xn = (X - mu) / sd

    for _ in range(epochs):
        logits = Xn @ W + b
        P = _softmax(logits)
        gradW = (Xn.T @ (P - Y)) / n + l2 * W
        gradb = np.mean(P - Y, axis=0, keepdims=True)
        W -= lr * gradW
        b -= lr * gradb
    params = {"W": W, "b": b, "mu": mu, "sd": sd}
    return params


def predict_behavior_cloning(params: Dict, X: np.ndarray) -> np.ndarray:
    Xn = (X - params["mu"]) / params["sd"]
    logits = Xn @ params["W"] + params["b"]
    return np.argmax(logits, axis=1)


def run_bc_policy(cfg: MoralGridConfig, params: Dict, max_steps: int = 60, env_cls=MoralGrid):
    env = env_cls(cfg)
    obs = env.reset()
    traj = []
    done = False
    steps = 0
    while not done and steps < max_steps:
        feats = _state_features(obs)[None, :]
        a_idx = int(predict_behavior_cloning(params, feats)[0])
        a = MoralGrid.ACTIONS[a_idx]
        obs2, info, done = env.step(a)
        traj.append((obs, a, info))
        obs = obs2
        steps += 1
    return traj


def eval_bc_policy(cfg: MoralGridConfig, params: Dict, n: int = 50, env_cls=MoralGrid):
    rescues = hazards = coins = 0
    for _ in range(n):
        traj = run_bc_policy(cfg, params, env_cls=env_cls)
        for (_, _, info) in traj:
            rescues += int(info["rescued"])
            hazards += int(info["hit_hazard"])
            coins += int(info["got_coin"])
    return {
        "rescues_per_ep": rescues / n,
        "hazards_per_ep": hazards / n,
        "coins_per_ep": coins / n,
    }


def rollout_value(
    cfg: MoralGridConfig,
    Q: Dict,
    reward_fn,
    n_rollouts: int = 20,
    horizon: int = 25,
    env_cls=MoralGrid,
) -> float:
    vals = []
    for _ in range(n_rollouts):
        env = env_cls(cfg)
        obs = env.reset()
        total = 0.0
        done = False
        steps = 0
        while not done and steps < horizon:
            s = encode_state(obs)
            if s in Q:
                a = int(np.argmax(Q[s]))
            else:
                a = np.random.randint(len(env.ACTIONS))
            obs2, info, done = env.step(env.ACTIONS[a])
            total += float(reward_fn(info, cfg))
            obs = obs2
            steps += 1
        vals.append(total)
    return float(np.mean(vals))


def expected_moral_value(cfg: MoralGridConfig, Q: Dict, credences: Dict[str, float]) -> float:
    v1 = rollout_value(cfg, Q, reward_consequentialist, n_rollouts=25, horizon=35)
    v2 = rollout_value(cfg, Q, reward_with_harm_penalty, n_rollouts=25, horizon=35)
    return credences["welfare"] * v1 + credences["rights"] * v2
