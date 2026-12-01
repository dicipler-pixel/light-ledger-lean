#!/usr/bin/env python3
"""Exact certificate for the finite h=5 Singer-gap moment argument.
All decisions use Fraction and integer arithmetic. Square roots are rounded
upwards to rationals, never to floating point. See effective_h5.md for proof.
"""
from fractions import Fraction as Q
from math import isqrt


def sqrt_up(x: Q, scale=10**100) -> Q:
    """A rational upper bound for sqrt(x), certified by integer comparisons."""
    assert x >= 0
    numerator = x.numerator * scale * scale
    denominator = x.denominator
    r = isqrt(numerator // denominator)
    while r * r * denominator < numerator:
        r += 1
    while r - 1 >= 0 and (r - 1) * (r - 1) * denominator >= numerator:
        r -= 1
    ans = Q(r, scale)
    assert ans * ans >= x
    if ans:
        previous = ans - Q(1, scale)
        assert previous < 0 or previous * previous < x
    return ans


def certificate(delta: Q, verbose=True):
    assert Q(0) < delta <= Q(1, 2)
    eta = [None] * 6
    eta[1] = Q(17, 2) * delta
    rows = []
    for r in range(2, 6):
        H = sum(eta[1:r])
        radical = sqrt_up(2 * H)
        E = (35 * r + 1) * delta + 2 * radical
        eta[r] = (2 * r + 1) * E
        assert 2 * radical >= 2 * sqrt_up(2 * H)
        rows.append((r, H, radical, E, eta[r]))
    R = sum((6 - r) * eta[r] for r in range(1, 6))
    # 3 < pi < 22/7 gives
    # 6-20/pi+6*pi*R < -4/11+(132/7)*R; R<7/363 certifies negativity.
    limit = Q(7, 363)
    assert R < limit, (R, limit)
    if verbose:
        print(f"delta = {delta}")
        print(f"eta_1 = {eta[1]}")
        for r, H, radical, E, value in rows:
            print(f"r={r}: sqrt_up(2H)={radical}, E={E}, eta={value}")
        print(f"R = {R}")
        print(f"R < 7/363: {R} < {limit}")
        print("certified margin:", limit - R)
        print("negativity bound: 6-20/pi+6*pi*R < -4/11+(132/7)R < 0")
    return eta, R


def check_singer_algebra():
    """Replay the elementary exact inequalities used for the q threshold."""
    for n in range(1, 31):
        for q in range(max(2, n), 301):
            k = q + 1
            v = q * q + q + 1
            A_num = q + 2 * k * (n - 1) + (n - 1) ** 2
            for e in range(n):
                s = k - e
                if s <= 0:
                    continue
                A = Q(A_num, s * s)
                assert abs(Q(v - s * s, s * s)) <= A
                if q >= 2 * n:
                    assert s >= Q(q, 2)
                    assert Q(n, s) <= Q(2 * n, q)
                    assert A <= Q(24 * n, q)
                    rho = max(Q(0), Q(1, 2) - Q((s - n + 1) * (s - n), 2 * v))
                    assert rho <= Q(2 * n, q), (n, q, e, rho)


if __name__ == "__main__":
    check_singer_algebra()
    print("Singer polynomial inequality grid: OK")
    print("\nRobust backup certificate (delta=10^-72):")
    certificate(Q(1, 10**72))
    print("\nCertificate chosen in the write-up (delta=10^-71):")
    certificate(Q(1, 10**71))
