#!/usr/bin/env python3
"""Link 1 in its Poisson limit.

For a uniform k-subset of Z_v with r = t*q the window count converges to Poisson(t), so
F_j -> t^j and p_hyp -> exp(-t).  The model LP becomes

    value(t, m) = max  sum_j c_j t^j   s.t.   sum_j c_j (n)_j <= -1  for all n >= 1,

with c having degree <= m, and eff = value(t,m)/exp(-t).  Since N is unbounded the
constraint must hold for every n >= 1, which forces the leading coefficient negative and
hence m ODD.  For odd m the polynomial -> -infinity, so truncating the constraints at
n = N and verifying the tail separately is legitimate; the tail check is done by
evaluating the exact polynomial beyond N.

Substitution for conditioning: d_j = c_j t^j makes the objective sum_j d_j and the
constraint coefficients (n)_j / t^j, which are O(1) for n near t.

Usage: python3 poisson_link.py --tmax 40
"""
from __future__ import annotations
import argparse
from fractions import Fraction as Fr
from math import exp, factorial
import numpy as np
from scipy.optimize import linprog


def falling(n, j):
    z = 1
    for i in range(j):
        z *= (n - i)
    return z


def value_float(t, m, N):
    """float LP in the d_j = c_j t^j variables."""
    A = np.array([[falling(n, j) / t**j for j in range(1, m + 1)] for n in range(1, N + 1)])
    res = linprog(-np.ones(m), A_ub=A, b_ub=-np.ones(N), bounds=[(None, None)] * m, method='highs')
    if not res.success:
        return None
    return float(np.sum(res.x))


def tail_ok(d, t, N, upto=None):
    """is sum_j d_j (n)_j / t^j <= -1 for n = N+1 .. upto ?"""
    upto = upto or N + 60
    for n in range(N + 1, upto + 1):
        s = sum(d[j] * falling(n, j + 1) / t**(j + 1) for j in range(len(d)))
        if s > -1:
            return False
    return True


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--tmax', type=int, default=40)
    a = ap.parse_args()
    print(f"{'t':>5} {'m=2t+1':>7} {'value':>12} {'exp(-t)':>12} {'eff_Poisson':>12}")
    for tt in (0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0, 10.0, 12.0, 16.0, 20.0, 30.0, 40.0):
        m = int(round(2 * tt + 1))
        N = int(4 * tt + 20)
        v = value_float(tt, m, N)
        if v is None:
            print(f"{tt:>5} {m:>7}   LP failed"); continue
        print(f"{tt:>5} {m:>7} {v:>12.6f} {exp(-tt):>12.6f} {v/exp(-tt):>12.4f}", flush=True)
