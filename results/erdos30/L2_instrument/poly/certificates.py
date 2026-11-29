#!/usr/bin/env python3
"""Exact polynomial lower bounds for empty-window probabilities.

If P(0)=1 and P(n)<=0 for every integer n>=1, then
Pr(N=0) >= E P(N).  The polynomials below are normalized products with
integer roots.  All moment evaluations and sign checks use exact rationals.
"""
from fractions import Fraction
import json
from math import prod
from pathlib import Path
import sympy as sp

CASES = [
    (25, 3, (1, 3, 4, 6, 7)),
    (31, 3, (1, 3, 4, 6, 7)),
    (25, 4, (1, 3, 4, 5, 6, 8, 9)),
    (31, 4, (1, 3, 4, 5, 6, 8, 9)),
]


def stirling_table(m):
    S = [[Fraction(0) for _ in range(m+1)] for _ in range(m+1)]
    S[0][0] = Fraction(1)
    for n in range(1, m+1):
        for k in range(1, n+1):
            S[n][k] = k*S[n-1][k] + S[n-1][k-1]
    return S


def evaluate(roots, rec):
    m = len(roots)
    q, k = rec['q'], rec['k']
    x = sp.symbols('x')
    P = sp.prod(x-a for a in roots) / sp.prod(-a for a in roots)
    P = sp.expand(P)
    assert P.subs(x, 0) == 1
    # Every n larger than max(roots) is negative because m is odd; the
    # finite check covers 1,...,max(roots).
    assert m % 2 == 1
    for n in range(1, max(roots)+1):
        assert P.subs(x, n) <= 0, (roots, n, P.subs(x, n))
    F = [Fraction(s) for s in rec['factorial_moments'][:m+1]]
    S = stirling_table(m)
    raw = [Fraction(1)]
    for j in range(1, m+1):
        raw.append(sum(S[j][i]*F[i] for i in range(1, j+1)))
    value = sum(Fraction(c) * raw[j] for j, c in enumerate(sp.Poly(P, x).all_coeffs()[::-1]))
    zero = Fraction(rec['zero_fraction'])
    assert 0 < value <= zero, (q, roots, value, zero)
    return {
        'q': q, 'r': rec['r'], 't': rec['t'], 'roots': roots,
        'polynomial': str(P), 'lower_bound': str(value),
        'lower_bound_decimal': float(value), 'empty_fraction': str(zero),
        'consequence': f'some unit image has an empty {rec["r"]}-window, equivalently Gamma >= {rec["r"]+1}',
    }


if __name__ == '__main__':
    records = json.loads(Path('moments_16_31.json').read_text())['rows']
    indexed = {(rec['q'], rec['t']): rec for rec in records}
    out = [evaluate(roots, indexed[q, t]) for q, t, roots in CASES]
    Path('certificates.json').write_text(json.dumps(out, indent=2)+'\n')
    for rec in out:
        print(json.dumps(rec, indent=2))
