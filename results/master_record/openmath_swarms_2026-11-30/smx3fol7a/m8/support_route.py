#!/usr/bin/env python3
"""Exact replay for the support second-moment calculations.

Only integer arithmetic and Fraction are used for decisions.  Run with
    python3 support_route.py
"""
from fractions import Fraction
from math import gcd, isqrt


def units(d):
    return [u for u in range(d) if gcd(u, d) == 1]


def phi(n):
    return sum(gcd(a, n) == 1 for a in range(1, n + 1))


def divisors(n):
    return [a for a in range(1, n + 1) if n % a == 0]


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def coverage(P, d, u, r, f=None):
    """C_u(a)=sum_{j<r} weight(u^{-1}(a+j)); P is used if f is None."""
    ui = pow(u, -1, d)
    if f is None:
        return [sum((ui * (a + j)) % d in P for j in range(r))
                for a in range(d)]
    return [sum(f[(ui * (a + j)) % d] for j in range(r))
            for a in range(d)]


def moments(C):
    return sum(C), sum(c * c for c in C)


def average_Q_formula(P, d, r):
    """Equation (avg) in proof.md, as an exact rational number."""
    A = {g: 0 for g in divisors(d) if g < d}
    for x in P:
        for y in P:
            if x != y:
                A[gcd((y - x) % d, d)] += 1
    ans = Fraction(r * len(P))
    for g, Ag in A.items():
        Tg = sum(r - h for h in range(1, r) if gcd(h, d) == g)
        ans += 2 * Fraction(Ag * Tg, phi(d // g))
    return ans


def verify_average_formula():
    # Exhaustive over all nonempty subsets for d<=7, and selected larger cases.
    tests = []
    for d in range(2, 8):
        tests += [(d, mask) for mask in range(1, 1 << d)]
    tests += [(9, 0b101011101), (10, 0b110101011), (12, 0b101101011101)]
    for d, mask in tests:
        P = {x for x in range(d) if (mask >> x) & 1}
        for r in range(2, min(d, 6) + 1):
            direct = Fraction(sum(moments(coverage(P, d, u, r))[1]
                                  for u in units(d)), phi(d))
            assert direct == average_Q_formula(P, d, r), (d, mask, r)
    print(f"average moment identity: {len(tests)} supports passed")


def verify_q7():
    # This explicit set is checked to be Singer; no finite-field code is needed.
    v, d, q, n = 57, 19, 7, 3
    D = [8, 15, 19, 38, 48, 50, 51, 56]
    diffs = [(a - b) % v for a in D for b in D if a != b]
    assert len(D) == q + 1 and sorted(diffs) == list(range(1, v))
    f = [sum(a % d == x for a in D) for x in range(d)]
    P = {x for x in range(d) if f[x]}
    assert P == {0, 8, 10, 12, 13, 15, 18}
    assert sorted(f) == [0] * 12 + [1] * 6 + [2]
    assert sum(f) == 8 and sum(x * x for x in f) == 10

    # The two support second moments quoted in the problem.
    assert moments(coverage(P, d, 1, 2)) == (14, 18)
    assert moments(coverage(P, d, 4, 2)) == (14, 20)

    # Length-three support moments and the optimal binary quadratic criterion.
    support = {}
    for u in units(d):
        C = coverage(P, d, u, 3)
        F, Q = moments(C)
        assert F == 21 and max(C) <= 3
        support[u] = Q
        assert Q > 27             # Q > (r+1)F-rd = 4*21-3*19
        assert min(C) == 0        # the conclusion is independently visible
    assert support[1] == 35 and support[4] == 37
    assert sum(support.values()) == 18 * 35

    # The multiset counterpart quoted in the problem.
    for u in units(d):
        C = coverage(P, d, u, 3, f)
        assert moments(C) == (24, 48)
        assert max(C) <= 4
        assert sum((c - 1) * (4 - c) for c in C) == -4
        assert min(C) == 0

    # At r=4 the absolute capacity upper bound is 64, exactly the threshold;
    # hence no strict second-moment certificate is possible.
    assert max(moments(coverage(P, d, u, 4))[1] for u in units(d)) == 58
    assert 4 * 7 + 3 * 4 * 3 == 64 == 5 * (4 * 7) - 4 * 19
    print("q=7 Singer, support/multiset moments, and r=4 ceiling passed")


def Rtot(d):
    """max_{ell|d} ell/phi(ell), together with a maximizing divisor."""
    return max((Fraction(ell, phi(ell)), ell) for ell in divisors(d))


def sufficient_condition(q):
    assert q % 3 == 1 and len(factor(q)) == 1
    d = (q * q + q + 1) // 3
    R, ell = Rtot(d)
    return d > (q - 1) * R, d, R, ell


def capacity_root(r, n=3):
    """B(r): exact largest-integer calculation, with no floating square root."""
    b = (1 + isqrt(1 + 8 * n * (r - 1))) // 2
    while (b + 1) * b <= 2 * n * (r - 1):
        b += 1
    while b * (b - 1) > 2 * n * (r - 1):
        b -= 1
    return min(r, b)


def capacity_certificate(q, t):
    """Return (truth, slack, r, B) for criterion (D) in proof.md."""
    assert q % 3 == 1 and len(factor(q)) == 1 and t >= 1
    m = (q - 1) // 3
    r = m + t
    d = (q * q + q + 1) // 3
    R, _ = Rtot(d)
    kappa = 3 - Fraction(2 * (q - 1)) * R / d
    B = capacity_root(r)
    slack = kappa * r * (r - 1) - B * (q * r - d)
    return slack > 0, slack, r, B


def verify_small_prime_powers():
    seen = []
    for q in range(4, 97):
        if q % 3 == 1 and len(factor(q)) == 1:
            ok, d, R, ell = sufficient_condition(q)
            assert ok, (q, d, R)
            seen.append((q, d, str(R)))
    expected_q = [4, 7, 13, 16, 19, 25, 31, 37, 43, 49, 61, 64,
                  67, 73, 79]
    assert [x[0] for x in seen] == expected_q
    print("exact totient condition: all 15 prime powers 4<=q<97 passed")

    # Exact endpoint facts used in the q>=97 proof (e<68/25).
    assert 2 ** 12 > 3169
    assert 3169 * 25 > 96 * 12 * 68
    # The divisor-weight bound T_g<=r(r-1)/(2g) used in (4).
    for d in range(2, 100):
        for r in range(2, d + 1):
            for g in divisors(d)[:-1]:
                Tg = sum(r - h for h in range(1, r) if gcd(h, d) == g)
                assert 2 * g * Tg <= r * (r - 1), (d, r, g)
    # Algebra for the next-window obstruction, q=3m+1, r=m+2:
    # [q*r-d] - 3*(r-1) = m-2.
    for m in range(2, 1000):
        q = 3 * m + 1
        d = (q * q + q + 1) // 3
        r = m + 2
        assert q * r - d - 3 * (r - 1) == m - 2
    print("large-q endpoint bounds and next-window algebra passed")


def verify_capacity_certificates():
    # Maximal t within the exact sufficient criterion (D), searched over all
    # 1<=t<=m.  This does not assume monotonicity of the criterion.
    expected = {4: 1, 7: 1, 13: 1, 16: 1, 19: 1, 25: 2,
                31: 2, 37: 2, 49: 2, 97: 3, 343: 5}
    for q, wanted in expected.items():
        m = (q - 1) // 3
        good = [t for t in range(1, m + 1)
                if capacity_certificate(q, t)[0]]
        assert good and max(good) == wanted, (q, good, wanted)
    # Directly confirm the pointwise capacity bound on the explicit q=7 set.
    d = 19
    P = {0, 8, 10, 12, 13, 15, 18}
    for r in range(2, 10):
        B = capacity_root(r)
        for u in units(d):
            assert max(coverage(P, d, u, r)) <= B
    print("capacity-root criterion: finite maxima and q=7 pointwise bound passed")


if __name__ == "__main__":
    verify_average_formula()
    verify_q7()
    verify_small_prime_powers()
    verify_capacity_certificates()
    print("ALL EXACT CHECKS PASSED")
