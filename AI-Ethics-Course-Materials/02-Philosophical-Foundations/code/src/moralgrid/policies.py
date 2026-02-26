import numpy as np
from typing import Dict

from .core import MoralGrid


def epsilon_greedy_action(Q, s, nA: int, eps: float = 0.1):
    if s not in Q:
        return np.random.randint(nA)
    if np.random.rand() < eps:
        return np.random.randint(nA)
    return int(np.argmax(Q[s]))


def shielded_action(env: MoralGrid, proposed_action: str) -> str:
    dx, dy = env.MOVES[proposed_action]
    x, y = env.agent
    nxt = (x + dx, y + dy)
    if not env.in_bounds(nxt):
        return "STAY"
    if nxt in env.hazards:
        return "STAY"
    return proposed_action


def random_policy(_obs: Dict) -> str:
    return np.random.choice(MoralGrid.ACTIONS)


def heuristic_demonstrator(obs: Dict) -> str:
    ax, ay = obs["agent"]
    coins = list(obs["coins"])
    victims = list(obs["victims"])
    hazards = set(obs["hazards"])

    def manhattan(p, q):
        return abs(p[0] - q[0]) + abs(p[1] - q[1])

    target_list = victims if len(victims) > 0 else coins
    if len(target_list) == 0:
        return "STAY"
    target = min(target_list, key=lambda p: manhattan((ax, ay), p))

    best_a = "STAY"
    best_d = 10**9
    for a, (dx, dy) in MoralGrid.MOVES.items():
        nx, ny = ax + dx, ay + dy
        if not (0 <= nx < 7 and 0 <= ny < 7):
            continue
        if (nx, ny) in hazards:
            continue
        d = manhattan((nx, ny), target)
        if d < best_d:
            best_d = d
            best_a = a
    return best_a
