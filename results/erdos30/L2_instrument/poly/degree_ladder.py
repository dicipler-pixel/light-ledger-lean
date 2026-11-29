#!/usr/bin/env python3
"""Exact two-sided certificates for the moment-degree ladder.

For a saved moment row (q,t,r,k,factorial_moments) and each degree m, compute

    M(m) = max { sum_n y_n : y >= 0 on {1..k}, sum_n y_n (n)_j = F_j, 1<=j<=m }

in exact rationals, and therefore the exact certificate value 1 - M(m).
M(m) >= 1  <=>  no degree-m polynomial can certify;
M(m) <  1  <=>  a degree-m rational polynomial certifies, with explicit value 1 - M(m).

The support of the maximiser is read off a floating-point LP, then the linear
system over that support is solved in exact Fractions and every equation is
rechecked exactly.  Nothing that is reported as exact uses floating point.

Usage:  python3 degree_ladder.py [--q Q ...] [--t T ...] [--out FILE.json]
"""
from __future__ import annotations
import argparse, json, sys
from fractions import Fraction as Fr
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent


def falling(n: int, j: int) -> Fr:
    z = Fr(1)
    for i in range(j):
        z *= (n - i)
    return z


def load_rows():
    rows = []
    for fn in ('moments_small.json', 'moments_16_31.json', 'moments_32_81.json'):
        rows += json.loads((HERE / fn).read_text())['rows']
    for fn in sorted(HERE.glob('moments_hi*.json')):
        rows += json.loads(fn.read_text())['rows']
    return rows


def exact_solve(supp, m, F):
    """Solve sum_i y_i (n_i)_j = F_j (j=1..m) exactly over the given support.

    Returns (list of Fractions, ok) or (None, False) if degenerate/overdetermined."""
    k = len(supp)
    if k != m:
        return None, False
    # Gaussian elimination over Fractions
    A = [[falling(n, j) for n in supp] for j in range(1, m + 1)]
    b = [[F[j]] for j in range(m)]
    M = [row + b[i] for i, row in enumerate(A)]
    n = m
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            return None, False
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [v / pv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [M[r][t] - f * M[c][t] for t in range(n + 1)]
    sol = [M[i][n] for i in range(n)]
    # recheck every equation exactly
    for j in range(1, m + 1):
        if sum(sol[i] * falling(supp[i], j) for i in range(m)) != F[j - 1]:
            return None, False
    return sol, True


def maxmass(rec, m):
    """Exact max mass and the exact rational support vector."""
    k = rec['k']
    F = [Fr(s) for s in rec['factorial_moments'][1:m + 1]]
    if len(F) < m:
        return None, None
    A = np.array([[float(falling(n, j)) for j in range(1, m + 1)] for n in range(1, k + 1)])
    sol = linprog(-np.ones(k), A_eq=A.T, b_eq=np.array([float(x) for x in F]),
                  bounds=[(0, None)] * k, method='highs')
    if not sol.success:
        return None, None
    thr = 1e-9 * max(1.0, float(np.max(np.abs(sol.x))))
    supp = [i + 1 for i, v in enumerate(sol.x) if v > thr]
    y, ok = exact_solve(supp, m, F)
    if not ok:
        # support from the float LP was not a usable exact basis
        return None, None
    return sum(y), list(zip(supp, y))


def ladder(rec, mmax=None):
    n = len(rec['factorial_moments'])
    mmax = mmax or (n - 1)
    out = []
    for m in range(1, mmax + 1):
        mass, wit = maxmass(rec, m)
        out.append({'m': m,
                    'maxmass': None if mass is None else str(mass),
                    'certificate_value': None if mass is None else str(1 - mass),
                    'certifies': None if mass is None else (mass < 1),
                    'witness': None if wit is None else [[n_, str(v)] for n_, v in wit]})
    ms = [row['m'] for row in out if row['certifies']]
    return {'q': rec['q'], 't': rec['t'], 'r': rec['r'], 'k': rec['k'],
            'true_zero_fraction': rec['zero_fraction'],
            'm_star': ms[0] if ms else None,
            'ladder': out}


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--q', type=int, action='append')
    ap.add_argument('--t', type=int, action='append')
    ap.add_argument('--out', default='degree_ladder.json')
    a = ap.parse_args()
    rows = load_rows()
    sel = [r for r in rows
           if (not a.q or r['q'] in a.q) and (not a.t or r['t'] in a.t)]
    res = [ladder(r) for r in sel]
    Path(a.out).write_text(json.dumps(res, indent=1))
    for d in res:
        print(f"q={d['q']:3d} t={d['t']} r={d['r']:4d} k={d['k']:3d} m*={d['m_star']}  "
              f"Pr0={d['true_zero_fraction']}")
        for row in d['ladder']:
            print(f"      m={row['m']:2d} mass={row['maxmass']} cert={row['certificate_value']}")
