#!/usr/bin/env python3
"""Exact replay checks for the stationary-limit audit.

No floating point arithmetic is used. Run: python3 audit_limit.py
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import sympy as sp


def ordered_difference_cap(P, d):
    counts = Counter((x - y) % d for x in P for y in P)
    return max((counts[a] for a in range(1, d)), default=0), counts


def check_block_pair_injection():
    """For all subsets of Z/d, d <= 10, check joint block capacity."""
    tested = 0
    for d in range(2, 11):
        for size in range(2, d + 1):
            for P_tuple in combinations(range(d), size):
                P = list(P_tuple)
                s = len(P)
                h = min(5, s - 1)
                cap, pair_counts = ordered_difference_cap(P, d)
                seen_keys = {}
                block_counts = Counter()
                for i in range(s):
                    for r in range(1, h + 1):
                        pair = (P[i], P[(i + r) % s])
                        if pair in seen_keys:
                            raise AssertionError((d, P, seen_keys[pair], (i, r)))
                        seen_keys[pair] = (i, r)
                        delta = (pair[1] - pair[0]) % d
                        assert delta != 0
                        block_counts[delta] += 1
                for delta, multiplicity in block_counts.items():
                    # Equality holds for h=s-1; for smaller h the remaining
                    # ordered pairs belong to longer blocks.
                    assert multiplicity <= pair_counts[delta]
                    if h == s - 1:
                        assert multiplicity == pair_counts[delta]
                    assert multiplicity <= cap
                tested += 1
    print(f"block-pair injection and joint capacity: {tested} cyclic sets passed")


def check_fourier_arithmetic():
    x = sp.symbols("x", real=True)
    half = sp.Rational(1, 2)
    c = sp.simplify(sp.integrate(sp.exp(3 * sp.pi * sp.I * x),
                                (x, -half, half)))
    assert c == -2 / (3 * sp.pi)
    h = 5
    pair_count = (h + 1) * h // 2
    assert pair_count == 15
    energy = sp.simplify((h + 1) + 2 * pair_count * c)
    assert energy == 6 - 20 / sp.pi
    # Exact rational certificate: pi < 22/7 and 3*(22/7) < 10.
    assert 3 * Fraction(22, 7) < Fraction(10)
    print(f"characteristic value c = {c}; formal energy = {energy} < 0")
    print("negativity certificate: pi < 22/7 and 3*(22/7) = 66/7 < 10")


def check_singer_example():
    """A (57,8,1) Singer set projecting to the stated q=7,d=19 support."""
    v, d, n = 57, 19, 3
    D = [0, 10, 12, 13, 18, 27, 34, 38]
    differences = Counter((x - y) % v for x in D for y in D)
    assert differences[0] == len(D)
    assert all(differences[a] == 1 for a in range(1, v))

    fibres = Counter(x % d for x in D)
    P = sorted(fibres)
    assert P == [0, 8, 10, 12, 13, 15, 18]
    k, s = len(D), len(P)
    assert sum(fibres.values()) == k
    assert sum(m * m for m in fibres.values()) == k + n - 1
    assert sum(m * (m - 1) for m in fibres.values()) == n - 1
    assert 2 * (k - s) <= n - 1

    cap, support_counts = ordered_difference_cap(P, d)
    assert cap <= n
    for u in range(1, d):
        if sp.gcd(u, d) != 1:
            continue
        uP = [(u * x) % d for x in P]
        ucap, ucounts = ordered_difference_cap(uP, d)
        assert ucap == cap
        assert all(ucounts[(u * a) % d] == support_counts[a]
                   for a in range(1, d))
    print("q=7 Singer projection: difference set, fibres, support and unit cap passed")


def main():
    check_block_pair_injection()
    check_fourier_arithmetic()
    check_singer_example()
    print("all exact checks passed")


if __name__ == "__main__":
    main()
