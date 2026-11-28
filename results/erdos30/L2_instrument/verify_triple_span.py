#!/usr/bin/env python3
"""Exact integer verification for the two homometric Sidon rulers.

No floating-point arithmetic is used.
"""
from itertools import combinations
from collections import Counter

R = (0, 2, 7, 18, 22, 31)
S = (0, 2, 15, 20, 24, 31)


def differences(A):
    return Counter(b - a for a, b in combinations(A, 2))


def moments(A, T):
    D = max(A) - min(A)
    c = [sum(i - T <= a < i for a in A) for i in range(1, D + T + 1)]
    assert sum(c) == len(A) * T
    return tuple(sum(x**p for x in c) for p in range(1, 5))


def triples(A, T):
    """Counts P_T and Q_T directly and through the window identity."""
    P = sum(max(0, T - (b - a)) for a, b in combinations(A, 2))
    Q = sum(max(0, T - (c - a)) for a, b, c in combinations(A, 3))
    m1, m2, m3, _ = moments(A, T)
    k = len(A)
    assert m2 == k*T + 2*P
    assert m3 == k*T + 6*P + 6*Q
    return P, Q


def gap_counts(A, T):
    g = Counter()
    for x, y, z in combinations(A, 3):
        if z - x < T:
            g[(y-x, z-y)] += 1
    # These three properties follow from Sidonicity, but verify them too.
    assert all(v == 1 for v in g.values())
    assert all(u != v for u, v in g)
    assert all(u == v or (v, u) not in g for u, v in g)
    return g


dr, ds = differences(R), differences(S)
assert len(dr) == len(ds) == 15
assert set(dr.values()) == set(ds.values()) == {1}
assert dr == ds
assert len(R) == len(S) == 6 and max(R) == max(S) == 31

print("common sorted positive differences:")
print(sorted(dr))
print("T | R moments (M1,M2,M3,M4) | S moments | (P_R,Q_R) | (P_S,Q_S)")
for T in (4, 5, 6, 8, 10, 12):
    mr, ms = moments(R, T), moments(S, T)
    pr, ps = triples(R, T), triples(S, T)
    assert pr[0] == ps[0]
    assert mr[:2] == ms[:2]
    print(T, mr, ms, pr, ps)
    gap_counts(R, T)
    gap_counts(S, T)

# Displayed counterexample from the report.
assert moments(R, 8) == (48, 76, 138, 280)
assert moments(S, 8) == (48, 76, 132, 244)
assert moments(R, 10)[2] > moments(S, 10)[2]
print("ALL EXACT INTEGER CHECKS PASSED")
