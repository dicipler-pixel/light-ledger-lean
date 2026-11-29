#!/usr/bin/env python3
"""Exact rational degree ladder via sympy's rational simplex.

Same object as degree_ladder.py -- the maximum mass of a nonnegative measure on
{1..k} matching the first m falling moments, and therefore the certificate value
1 - mass -- but solved entirely in rational arithmetic instead of floating point.
Slower, and used where the floating-point LP is ill-conditioned (large k, large m).

Usage: python3 exact_ladder.py --q 64 --t 8 [--mmax 18] [--out exact_ladder.json]
"""
from __future__ import annotations
import argparse, json, time
from fractions import Fraction as Fr
from pathlib import Path
import sympy as sp
from sympy.solvers.simplex import lpmin
import degree_ladder as D

HERE = Path(__file__).resolve().parent


def exact_maxmass(rec, m, k):
    F = [Fr(s) for s in rec['factorial_moments'][1:m + 1]]
    y = sp.symbols(f'y1:{k+1}')
    eqs = [sp.Eq(sum(y[n - 1] * sp.Integer(D.falling(n, j)) for n in range(1, k + 1)),
                  sp.Rational(F[j - 1])) for j in range(1, m + 1)]
    val, sol = lpmin(-sum(y), eqs + [yi >= 0 for yi in y])
    return -Fr(str(val))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--q', type=int, action='append', required=True)
    ap.add_argument('--t', type=int, action='append')
    ap.add_argument('--mmax', type=int, default=18)
    ap.add_argument('--out', default='exact_ladder.json')
    a = ap.parse_args()
    rows = D.load_rows()
    # keep the row with the most moments for each (q,t)
    best = {}
    for r in rows:
        if r['q'] in a.q and (not a.t or r['t'] in a.t):
            key = (r['q'], r['t'])
            if key not in best or len(r['factorial_moments']) > len(best[key]['factorial_moments']):
                best[key] = r
    out = []
    for key in sorted(best):
        rec = best[key]
        k, avail, zero = rec['k'], len(rec['factorial_moments']) - 1, rec['zero_fraction']
        mstar, ladder = None, []
        for m in range(1, min(a.mmax, avail) + 1):
            t0 = time.time()
            mass = exact_maxmass(rec, m, k)
            ladder.append({'m': m, 'maxmass': str(mass), 'cert': str(1 - mass)})
            if mass < 1 and mstar is None:
                mstar = m
            print(f"  q={rec['q']:3d} t={rec['t']} m={m:2d} mass={float(mass):.9f} "
                  f"cert={float(1-mass):+.2e} [{time.time()-t0:.1f}s]", flush=True)
        out.append({'q': rec['q'], 't': rec['t'], 'k': k, 'r': rec['r'],
                    'true_zero_fraction': zero, 'm_star': mstar, 'ladder': ladder})
        print(f"==> q={rec['q']} t={rec['t']} m*={mstar}  (2t-1={2*rec['t']-1})  Pr0={zero}", flush=True)
    Path(a.out).write_text(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
