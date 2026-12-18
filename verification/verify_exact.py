#!/usr/bin/env python3
"""Exact rational verification of discrete alternation and correction weights."""

from fractions import Fraction as F
from itertools import combinations
from math import comb


def krawtchouk(j, m, w):
    """Normalized Krawtchouk moment on masks of fixed weight w."""
    return sum(
        (-1) ** s * comb(w, s) * comb(m - w, j - s)
        for s in range(j + 1)
        if s <= w and j - s <= m - w
    ) / F(comb(m, j))


def lagrange(nodes, i, w):
    value = F(1)
    for l, b in enumerate(nodes):
        if i != l:
            value *= F(w - b, nodes[i] - b)
    return value


def extremal_nodes(m, k):
    """Exhaustive search for a feasible alternating dual on the integer grid."""
    for nodes in combinations(range(m + 1), k + 1):
        if all(
            abs(sum((-1) ** i * lagrange(nodes, i, w)
                    for i in range(k + 1))) <= 1
            for w in range(m + 1)
        ):
            return nodes
    raise RuntimeError("No alternating feasible polynomial found")


def chebyshev(k, x):
    if k == 0:
        return F(1)
    a, b = F(1), x
    for _ in range(2, k + 1):
        a, b = b, 2 * x * b - a
    return b


def correction(m, k, r):
    """Return exact q_w and a feasible dual, using Lagrange interpolation."""
    nodes = extremal_nodes(m, k)
    p = (1 - r) / 2
    binomial = [F(comb(m, w)) * p**w * (1 - p)**(m - w)
                for w in range(m + 1)]
    q = [F(0)] * (m + 1)
    for i, w in enumerate(nodes):
        q[w] = sum(binomial[t] * lagrange(nodes, i, t)
                   for t in range(m + 1))
    dual = [
        sum((-1) ** i * lagrange(nodes, i, w) for i in range(k + 1))
        for w in range(m + 1)
    ]
    return nodes, q, dual, binomial


def verify(m, k, r):
    nodes, q, dual, binomial = correction(m, k, r)
    # Primal feasibility and alternating signs.
    assert all((-1) ** i * q[w] > 0 for i, w in enumerate(nodes))
    for j in range(k + 1):
        assert sum(q[w] * krawtchouk(j, m, w)
                   for w in range(m + 1)) == r**j
    # Dual feasibility and exact equality: this certifies each finite optimum.
    gamma = sum(abs(x) for x in q)
    assert max(map(abs, dual)) <= 1
    assert all(dual[w] == (-1) ** i for i, w in enumerate(nodes))
    assert gamma == sum(q[w] * dual[w] for w in range(m + 1))
    assert gamma == sum(binomial[w] * dual[w] for w in range(m + 1))
    assert r**k <= gamma <= min(chebyshev(k, r), r**m)
    if k == 1:
        assert gamma == r
    if k == 2:
        factor = F(m - 1, m) if m % 2 == 0 else F(m, m + 1)
        assert gamma == 1 + 2 * (r*r - 1) * factor
    if k == m:
        assert q == binomial
        assert gamma == r**m
    return nodes, gamma


def main():
    checks = 0
    printed = {(4, 2), (5, 2), (6, 3), (8, 3), (10, 3), (10, 4), (10, 10)}
    for m in range(1, 11):
        for k in range(1, m + 1):
            for r in (F(11, 10), F(3, 2), F(5, 2)):
                nodes, gamma = verify(m, k, r)
                checks += 1
                if r == F(3, 2) and (m, k) in printed:
                    print(f"m={m} k={k} r={r} nodes={nodes} "
                          f"Gamma={gamma} ({float(gamma):.8g}) "
                          f"full={r**m} Chebyshev={chebyshev(k, r)}")
    print(f"Passed {checks} exact rational primal/dual checks.")


if __name__ == "__main__":
    main()
