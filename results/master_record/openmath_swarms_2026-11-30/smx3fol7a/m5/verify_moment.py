#!/usr/bin/env python3
"""Independent symbolic/enumerative checks for effective_h5.md."""
from collections import Counter
from fractions import Fraction as Q
import sympy as sp

# The ordered off-diagonal pairs in the 6x6 square have class sizes 2(6-r).
for s in range(6, 15):
    counts = Counter()
    starts = Counter()
    for i in range(s):
        for j in range(6):
            for k in range(6):
                if j == k:
                    continue
                r = j - k if j > k else k - j
                if j > k:
                    counts[r] += 1
                    starts[(i + k) % s, r] += 1
    assert counts == Counter({r: s * (6 - r) for r in range(1, 6)})
    # Including the conjugate doubles these coefficients.
    assert all(2 * counts[r] == 2 * s * (6 - r) for r in range(1, 6))
    for i in range(s):
        for r in range(1, 6):
            assert starts[i, r] == 6 - r
print("off-diagonal block coefficients and stationarity enumeration: OK")

x, y, r = sp.symbols("x y r", real=True)
character_integrals = []
for ell in range(1, 6):
    value = sp.integrate(sp.exp(3 * sp.pi * sp.I * (x - ell)),
                         (x, ell - sp.Rational(1, 2), ell + sp.Rational(1, 2)))
    value = sp.simplify(value)
    assert value == -2 / (3 * sp.pi), (ell, value)
    character_integrals.append(value)
constant = sp.simplify(6 + 2 * sum((6 - ell) * character_integrals[ell-1]
                                  for ell in range(1, 6)))
assert constant == 6 - 20 / sp.pi
print("uniform-law Fourier integrals: OK")
print("final constant:", constant)

# Exact rational endpoint of the negativity certificate.
assert Q(6, 1) - Q(70, 11) == Q(-4, 11)
assert Q(132, 7) * Q(7, 363) == Q(4, 11)
print("pi<22/7 rational negativity reduction: OK")

# Conversion from delta*d/s to (delta/2)*d/q, using 1<=s<=q+1.
delta = Q(1, 10**71)
q_min = Q(3, 1) / delta + 1
q = sp.symbols("q", positive=True)
# (3/2+delta)q-(3/2+delta/2)(q+1) = delta*q/2-(3/2+delta/2).
coefficient = delta / 2
constant_term = -(Q(3, 2) + delta / 2)
assert coefficient * q_min + constant_term == 0
assert coefficient * (q_min + 1) + constant_term > 0
print("d/s to d/q conversion at q>=3/delta+1: OK")
