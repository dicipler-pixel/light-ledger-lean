#!/usr/bin/env python3
"""Exact Singer-line and projected-gap checks for S_u(r)=H+u^(-1)J_r.

All decisions use integer arithmetic. The finite-field constructor uses a
primitive polynomial over F_p, so x generates F_{q^3}^*. If v=q^2+q+1,
D={i in Z_v : Tr(x^i)=0} is a Singer (v,q+1,1) difference set; the script
checks the defining difference property rather than assuming it.
"""
from __future__ import annotations
import argparse
import math
import random


def factor_distinct(n: int) -> list[int]:
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out.append(n)
    return out


def trim(a: list[int], p: int) -> list[int]:
    a = [x % p for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def polymul(a: list[int], b: list[int], p: int) -> list[int]:
    if not a or not b:
        return []
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] = (c[i + j] + x * y) % p
    return trim(c, p)


def polymod(a: list[int], f: list[int], p: int) -> list[int]:
    a = trim(a[:], p)
    inv = pow(f[-1], -1, p)
    while len(a) >= len(f) and a:
        k = len(a) - len(f)
        c = a[-1] * inv % p
        for j in range(len(f)):
            a[j + k] = (a[j + k] - c * f[j]) % p
        a = trim(a, p)
    return a


def powmod(a: list[int], e: int, f: list[int], p: int) -> list[int]:
    z = [1]
    while e:
        if e & 1:
            z = polymod(polymul(z, a, p), f, p)
        a = polymod(polymul(a, a, p), f, p)
        e //= 2
    return z


def polygcd(a: list[int], b: list[int], p: int) -> list[int]:
    while b:
        a, b = b, polymod(a, b, p)
    if not a:
        return []
    inv = pow(a[-1], -1, p)
    return [(x * inv) % p for x in a]


def is_irreducible(f: list[int], p: int) -> bool:
    L = len(f) - 1
    x = [0, 1]
    if powmod(x, p ** L, f, p) != x:
        return False
    for ell in factor_distinct(L):
        z = powmod(x, p ** (L // ell), f, p)
        z = trim([(z[i] if i < len(z) else 0) - (x[i] if i < len(x) else 0)
                  for i in range(max(len(z), len(x)))], p)
        if len(polygcd(f, z, p)) != 1:
            return False
    return True


def find_primitive_polynomial(p: int, L: int, seed: int = 20261130) -> list[int]:
    """Return monic f with x mod f primitive, using exact irreducibility tests."""
    rng = random.Random(seed + 1009 * p + L)
    N = p ** L - 1
    ell = factor_distinct(N)
    candidates = []
    if p == 2:
        known = {
            1: [1, 1], 2: [1, 1, 1], 3: [1, 1, 0, 1],
            4: [1, 1, 0, 0, 1], 6: [1, 1, 0, 0, 0, 0, 1],
            9: [1, 0, 0, 0, 1, 0, 0, 0, 0, 1],
            12: [1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
        }
        if L in known:
            candidates.append(known[L])
    while True:
        if candidates:
            f = candidates.pop()
        else:
            f = [rng.randrange(p) for _ in range(L)] + [1]
            if f[0] == 0:
                continue
        if not is_irreducible(f, p):
            continue
        x = [0, 1]
        if all(powmod(x, N // e, f, p) != [1] for e in ell):
            return f


class PrimeFieldExtension:
    def __init__(self, p: int, L: int):
        self.p = p
        self.L = L
        self.f = find_primitive_polynomial(p, L)
        self.zero = tuple([0] * L)
        self.one = tuple([1] + [0] * (L - 1))

    def reduce(self, a: tuple[int, ...]) -> tuple[int, ...]:
        r = polymod(list(a), self.f, self.p)
        return tuple(r + [0] * (self.L - len(r)))

    def add(self, a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple((a[i] + b[i]) % self.p for i in range(self.L))

    def mul(self, a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return self.reduce(tuple(polymul(list(a), list(b), self.p)))

    def pow(self, a: tuple[int, ...], e: int) -> tuple[int, ...]:
        z = self.one
        while e:
            if e & 1:
                z = self.mul(z, a)
            a = self.mul(a, a)
            e //= 2
        return z


def singer_difference_set(q: int, p: int, m: int) -> tuple[int, list[int], list[int]]:
    """Construct and exactly verify a Singer set, where q=p**m."""
    assert p ** m == q
    F = PrimeFieldExtension(p, 3 * m)
    v = q * q + q + 1
    x = tuple([0, 1] + [0] * (3 * m - 2))
    D = []
    a = F.one
    for i in range(v):
        tr = F.add(F.add(a, F.pow(a, q)), F.pow(a, q * q))
        if tr == F.zero:
            D.append(i)
        a = F.mul(a, x)
    assert F.pow(a, q - 1) == F.one and a != F.one
    assert len(D) == q + 1, (q, len(D))
    differences = [0] * v
    for a in D:
        for b in D:
            if a != b:
                differences[(a - b) % v] += 1
    assert differences[0] == 0
    assert all(c == 1 for c in differences[1:])
    return v, D, F.f


def support_and_gaps(D: list[int], d: int, u: int = 1) -> tuple[list[int], list[int]]:
    assert math.gcd(u, d) == 1
    P = sorted({(u * a) % d for a in D})
    s = len(P)
    gaps = [((P[(i + 1) % s] - P[i]) % d) or d for i in range(s)]
    assert sum(gaps) == d and min(gaps) >= 1
    return P, sorted(gaps)


def gap_excess(gaps: list[int], r: int) -> int:
    return sum(max(g - r, 0) for g in gaps)


def lines_and_b(v: int, D: list[int], S: set[int]) -> tuple[list[int], int, int]:
    counts = [sum(((a + c) % v) in S for a in D) for c in range(v)]
    missing = counts.count(0)
    b = sum(m - 1 for m in counts if m >= 2)
    assert sum(counts) == len(S) * len(D)
    assert sum(m * (m - 1) // 2 for m in counts) == len(S) * (len(S) - 1) // 2
    return counts, missing, b


def exact_unit_check(q: int, p: int, m: int, u: int, r: int):
    assert q % 3 == 1
    v, D, f = singer_difference_set(q, p, m)
    d = v // 3
    n = 3
    assert 1 <= r < d
    P, gaps = support_and_gaps(D, d, u)
    E = gap_excess(gaps, r)
    assert 0 <= E <= max(0, d - len(P) - r + 1)
    lifts = [U for U in range(1, v) if U % d == u % d and math.gcd(U, v) == 1]
    assert lifts
    results = []
    N = n * r
    T = N * (q + 1) - v
    for U in lifts:
        inv = pow(U, -1, v)
        S = {(h * d + inv * j) % v for h in range(n) for j in range(r)}
        assert len(S) == N
        counts, missing, b = lines_and_b(v, D, S)
        assert missing == n * E, (q, u, U, r, missing, n * E)
        assert b == T + missing
        # Lines differing by a multiple of d have identical S-intersection.
        C = counts[:d]
        assert counts == C * n
        assert sum(C) == r * (q + 1)
        assert sum(x * (x - 1) for x in C) == r * (N - 1)
        assert sum(x * x for x in C) == r * (q + N)
        # Flat projection differences make every nonzero residue a Q-Q value.
        # Hence C=k would force an r-interval I with I-I=Z/d, so 2r-1>=d.
        if 2 * r - 1 < d:
            assert max(C) <= q
        F = d * (N - q) - r * N
        assert sum((x - 1) * (q - x) for x in C) == F
        if E == 0 and 2 * r - 1 < d:
            assert F >= 0
        if E == 0 and r * (q + 1) > d:
            assert max(C) * (r * (q + 1) - d) >= r * (N - 1)
        chi = q**3 - N * q**2 + b * q + N - 1 - b
        assert chi == (q - 1) * missing == (q - 1) * n * E
        assert q * q - (N - 1) * q + b - N + 1 == missing
        results.append((U, missing, b, max(counts)))
    return {
        "q": q, "v": v, "d": d, "D": D, "primitive_polynomial": f,
        "u_mod_d": u, "r": r, "P": P, "sorted_gaps": gaps,
        "E": E, "T": T, "predicted_b": T + n * E,
        "sum_C": sum(C), "sum_C2": sum(x * x for x in C), "max_C": max(C),
        "lift_checks": results,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--p", type=int, default=7)
    ap.add_argument("--m", type=int, default=1)
    ap.add_argument("--u", type=int, default=1)
    ap.add_argument("--r", type=int, default=3)
    args = ap.parse_args()
    print(exact_unit_check(args.q, args.p, args.m, args.u, args.r))


if __name__ == "__main__":
    main()
