# SPDX-License-Identifier: MIT
"""Inverse odds bounds for finite public transcripts. All arithmetic is rational."""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F


def probability(values):
    values = tuple(map(F, values))
    if not values or min(values) < 0 or sum(values) != 1:
        raise ValueError("expected a probability law")
    return values


def dot(left, right):
    return sum((a * b for a, b in zip(left, right, strict=True)), F(0))


@dataclass(frozen=True)
class Guard:
    scope: str
    transcript: tuple
    direction: str
    coefficients: tuple


def prefix_masses(leaves, laws):
    """Sum every policy's leaf probabilities on the same prefix-free observable tree."""
    leaves = tuple(map(tuple, leaves))
    laws = tuple(probability(row) for row in laws)
    if not laws or not leaves or () in leaves or len(set(leaves)) != len(leaves):
        raise ValueError("expected nonempty unique leaves and at least one law")
    if any(len(row) != len(leaves) for row in laws):
        raise ValueError("invalid transcript dimensions")
    terminals = set(leaves)
    nodes = set(terminals)
    for leaf in leaves:
        nodes.update(leaf[:i] for i in range(len(leaf)))
    if any(n[:-1] in terminals for n in nodes if n):
        raise ValueError("a terminal transcript cannot also have children")
    parents = {node: [F(0)] * len(laws) for node in nodes}
    for i, leaf in enumerate(leaves):
        parents[leaf] = [row[i] for row in laws]
    for node in sorted(nodes, key=len, reverse=True):
        if node:
            parent = parents[node[:-1]]
            for i, mass in enumerate(parents[node]):
                parent[i] += mass
    return terminals, parents
