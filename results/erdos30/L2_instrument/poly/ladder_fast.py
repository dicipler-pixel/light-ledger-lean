#!/usr/bin/env python3
"""Exact all-degree ladder that scales to q = 256.

At degree m the primal is
      max  c.F   s.t.   sum_j c_j (n)_j <= -1   for n = 1..k,     c free,
with F_j = E[(N)_j].  The binding constraints are the SMALL n (and n = k): the falling
factorials grow so fast in n that large-n constraints are slack at the optimum.  So we
solve the LP exactly over the reduced node set

      nodes = {1, ..., min(k, 2t+12)} union {k}

and then VERIFY every constraint n = 1..k exactly in rational arithmetic.  If a
verification fails the node set is enlarged.  The reduction is what makes exact
arithmetic affordable at k = 257 (about 0.5 s per degree instead of 20 s).

Non-certification is the dual: max sum y over y >= 0 on the same reduced node set with
the first m falling moments fixed.  Any feasible y with mass >= 1 is a valid obstruction,
so restricting the support can only weaken the attempt, never invalidate it.

A cell is reported as a value only when BOTH sides are exact.  Otherwise the bracket is
reported and the cell is undetermined.

Usage: python3 ladder_fast.py --moments moments_hi_256.json --out ladder_256.json
"""
from __future__ import annotations
import argparse, json, time
from fractions import Fraction as Fr
from pathlib import Path
import sympy as sp
from sympy.solvers.simplex import lpmax

HERE = Path(__file__).resolve().parent


def falling(n, j):
    z = Fr(1)
    for i in range(j):
        z *= (n - i)
    return z


def _sym_from_c(m):
    return sp.symbols(f'c1:{m + 1}')


def cert_exact(rec, m, pad=12, padmax=40):
    """Exact certificate value at degree m, or None. All k constraints rechecked."""
    k = rec['k']
    F = [Fr(s) for s in rec['factorial_moments'][1:m + 1]]
    N = min(k, 2 * rec['t'] + pad)
    while True:
        nodes = sorted(set(range(1, N + 1)) | {k})
        c = _sym_from_c(m)
        cons = [sum(c[j - 1] * sp.Integer(falling(n, j)) for j in range(1, m + 1)) <= -1
                for n in nodes]
        try:
            val, sol = lpmax(sum(c[j - 1] * sp.Rational(F[j - 1]) for j in range(1, m + 1)), cons)
        except Exception:
            return None
        cw = [Fr(str(sol[s])) for s in sorted(sol, key=lambda z: int(str(z)[1:]))]
        ok = all(sum(cw[j - 1] * falling(n, j) for j in range(1, m + 1)) <= -1
                 for n in range(1, k + 1))
        if ok:
            return 1 + sum(cw[j - 1] * F[j - 1] for j in range(1, m + 1))
        if N >= k or pad >= padmax:
            return None
        pad += 8
        N = min(k, 2 * rec['t'] + pad)


def mass_exact(rec, m, pad=20, padmax=60):
    """Exact mass of a matching measure on a reduced support, or None."""
    k = rec['k']
    F = [Fr(s) for s in rec['factorial_moments'][1:m + 1]]
    N = min(k, 2 * rec['t'] + pad)
    while True:
        nodes = sorted(set(range(1, N + 1)) | {k})
        y = sp.symbols(f'y1:{len(nodes) + 1}')
        eqs = [sp.Eq(sum(y[i] * sp.Integer(falling(n, j)) for i, n in enumerate(nodes)),
                      sp.Rational(F[j - 1])) for j in range(1, m + 1)]
        try:
            val, sol = lpmax(sum(y), eqs + [yi >= 0 for yi in y])
        except Exception:
            return None
        return -Fr(str(lpmax_sum(var=val))) if False else Fr(str(val))
        N = min(k, 2 * rec['t'] + pad)


def run(rec, mmax):
    k = rec['k']
    avail = len(rec['factorial_moments']) - 1
    top = min(mmax, avail, k)
    t = rec['t']
    out = {'q': rec['q'], 't': t, 'r': rec['r'], 'k': k, 'lambda': rec['lambda'],
           'true_zero_fraction': rec['zero_fraction']}
    lo, hi = max(1, 2 * t - 5), min(top, 2 * t + 2)
    m1 = c1 = None
    for m in range(lo, hi + 1):
        v = cert_exact(rec, m)
        if v is not None and v > 0:
            m1, c1 = m, v
            break
    if m1 is None:
        out.update(m_star=None, note=f'no certificate in degree window [{lo},{hi}]')
        return out
    if m1 == 1:
        out.update(m_star=1, cert_value=str(c1),
                   mass_at_prev='n/a (degree 0 cannot certify)')
        return out
    mass = mass_exact(rec, m1 - 1)
    out.update(cert_value=str(c1), mass_at_prev=None if mass is None else str(mass))
    if mass is not None and mass >= 1:
        out['m_star'] = m1
    else:
        out['m_star'] = None
        out['note'] = f'certificate at {m1} but no exact obstruction at {m1 - 1}'
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--moments', required=True)
    ap.add_argument('--mmax', type=int, default=26)
    ap.add_argument('--out', default='ladder_fast.json')
    a = ap.parse_args()
    data = json.loads(Path(a.moments).read_text())
    rows = data['rows'] if isinstance(data, dict) else data
    res = []
    for rec in rows:
        t0 = time.time()
        r = run(rec, a.mmax)
        res.append(r)
        print(f"q={r['q']:4d} t={r['t']:2d} m*={r['m_star']} 2t-1={2*r['t']-1} "
              f"cert={str(r.get('cert_value'))[:20]} mass={str(r.get('mass_at_prev'))[:20]} "
              f"{r.get('note','')} [{time.time()-t0:.1f}s]", flush=True)
        Path(a.out).write_text(json.dumps(res, indent=1))
    print('wrote', a.out)
