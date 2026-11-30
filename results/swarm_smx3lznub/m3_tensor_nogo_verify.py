#!/usr/bin/env python3
"""Exact checks for proof.md; no floating point is used."""
from fractions import Fraction
from itertools import product
from math import isqrt
import random


def phi(k, m):
    return Fraction(k * k * m, k + m - 1) - m


def best(k):
    # The real maximizer is k*sqrt(k-1)-(k-1) < k*sqrt(k).
    # The proof, not this finite search bound, establishes the result.
    stop = isqrt(k * k * k) + 2
    return max((phi(k, m), m) for m in range(1, stop + 1))


def qbar(weights, k):
    q = Fraction(0)
    for t, wt in weights.items():
        for u, wu in weights.items():
            z = sum(a == b for a, b in zip(t, u))
            q += wt * wu * k**z
    return q


def qbar_by_subsets(weights, k, ms):
    d = len(ms)
    q = Fraction(0)
    for mask in range(1 << d):
        groups = {}
        for t, wt in weights.items():
            key = tuple(t[j] for j in range(d) if mask >> j & 1)
            groups[key] = groups.get(key, 0) + wt
        m_s = 1
        for j in range(d):
            if mask >> j & 1:
                m_s *= ms[j]
        q += (k - 1)**mask.bit_count() * sum(v * v for v in groups.values())
        # Exact check of the fiber Cauchy-Schwarz inequality used in (6).
        w = sum(weights.values())
        assert sum(v * v for v in groups.values()) >= Fraction(w * w, m_s)
    return q


def main():
    for k in range(1, 65):
        value, m = best(k)
        # Local integer optimality and exact algebra of the saving.
        assert value == phi(k, m)
        for j in (max(1, m - 1), m + 1):
            assert phi(k, j) <= value
        saving = k * k - value
        assert saving == m + Fraction(k * k * (k - 1), m + k - 1)
    print("exact B(k) optimization checks passed for k=1..64")

    random.seed(20261130)
    for d in (1, 2, 3):
        for k in range(2, 6):
            for ms in product(range(1, 4), repeat=d):
                points = list(product(*[range(m) for m in ms]))
                for _ in range(20):
                    weights = {t: random.randrange(5) for t in points
                               if random.random() < 0.6}
                    weights = {t: w for t, w in weights.items() if w}
                    if not weights:
                        continue
                    w = sum(weights.values())
                    direct = qbar(weights, k)
                    expanded = qbar_by_subsets(weights, k, ms)
                    assert direct == expanded
                    lower = w * w
                    for m in ms:
                        lower *= Fraction(m + k - 1, m)
                    assert direct >= lower
    print("exact tensor expansion and kernel lower-bound checks passed")

    # At D=B(k), every tested weighted tensor second-moment certificate
    # satisfies V*Qbar >= (k^d W)^2, exactly as the no-go proof predicts.
    for k in range(2, 15):
        diameter, _ = best(k)
        for d in (1, 2, 3):
            for ms in product(range(1, 5), repeat=d):
                points = list(product(*[range(m) for m in ms]))
                weights = {t: 1 for t in points}
                w = sum(weights.values())
                q = qbar(weights, k)
                volume_q = q
                for m in ms:
                    volume_q *= diameter + m
                assert volume_q >= k**(2 * d) * w * w
    print("exact no-contradiction checks passed at D=B(k)")

    for k in (2, 3, 10, 28):
        value, m = best(k)
        print(f"k={k}: m_opt={m}, B(k)={value}, k^2-B(k)={k*k-value}")


if __name__ == "__main__":
    main()
