#!/usr/bin/env python3
"""Exact rational degree ladder, solved in the PRIMAL form (small LP, free variables).

    value_m = max { sum_j c_j F_j : sum_j c_j (n)_j <= -1 for n = 1..k }

solved with sympy's rational simplex.  value_m > 0 iff a degree-m polynomial
P(x) = 1 + sum_j c_j (x)_j satisfies P(0)=1, P(n)<=0 on n>=1, E[P(N)]>0.

m*(q,t) = min{ m : value_m > 0 }.  The primal is m variables and k constraints,
far better conditioned than the dual's k variables, and its optimum equals
1 - (max mass of a matching measure) exactly.

Writes one JSON line per (q,t) as soon as it finishes, so partial results survive.

Usage: python3 exact_primal.py [--q 16 --q 25 ...] [--tmin 1] [--mmax 22] [--out exact_primal.json]
"""
from __future__ import annotations
import argparse, json, time
from fractions import Fraction as Fr
from pathlib import Path
import sympy as sp
from sympy.solvers.simplex import lpmax
import degree_ladder as D

HERE = Path(__file__).resolve().parent


def row_best():
    best = {}
    for r in D.load_rows():
        key = (r['q'], r['t'])
        if key not in best or len(r['factorial_moments']) > len(best[key]['factorial_moments']):
            best[key] = r
    return best


def primal_value(rec, m):
    F = [Fr(s) for s in rec['factorial_moments'][1:m + 1]]
    k = rec['k']
    c = sp.symbols(f'c1:{m+1}')
    cons = [sum(c[j - 1] * sp.Integer(D.falling(n, j)) for j in range(1, m + 1)) <= -1
            for n in range(1, k + 1)]
    obj = sum(c[j - 1] * sp.Rational(F[j - 1]) for j in range(1, m + 1))
    val, sol = lpmax(obj, cons)
    return 1 + Fr(str(val)), {str(s): str(v) for s, v in sol.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--q', type=int, action='append')
    ap.add_argument('--tmin', type=int, default=1)
    ap.add_argument('--mmax', type=int, default=22)
    ap.add_argument('--out', default='exact_primal.json')
    a = ap.parse_args()
    best = row_best()
    keys = sorted(k for k in best if (not a.q or k[0] in a.q) and k[1] >= a.tmin)
    out = []
    for key in keys:
        rec = best[key]
        avail = len(rec['factorial_moments']) - 1
        mstar, sat, ladder = None, None, []
        for m in range(1, min(a.mmax, avail) + 1):
            t0 = time.time()
            try:
                v, sol = primal_value(rec, m)
            except Exception as e:
                print(f"  q={rec['q']:4d} t={rec['t']} m={m:2d} LP FAILED {type(e).__name__}", flush=True)
                break
            ladder.append({'m': m, 'value': str(v), 'certifies': v > 0,
                           'witness': sol if v > 0 and mstar is None else None})
            if v > 0 and mstar is None:
                mstar = m
            if sat is None and v == Fr(rec['zero_fraction']):
                sat = m
            print(f"  q={rec['q']:4d} t={rec['t']} m={m:2d} value={float(v):+.6e} "
                  f"[{time.time()-t0:.1f}s]", flush=True)
        row = {'q': rec['q'], 't': rec['t'], 'k': rec['k'], 'r': rec['r'],
               'true_zero_fraction': rec['zero_fraction'],
               'm_star': mstar, 'saturates_at': sat, 'ladder': ladder}
        out.append(row)
        with open(a.out, 'w') as f:
            json.dump(out, f, indent=1)
        print(f"==> q={rec['q']} t={rec['t']} m*={mstar}  (2t-1={2*rec['t']-1})  sat={sat}  "
              f"Pr0={rec['zero_fraction']}", flush=True)


if __name__ == '__main__':
    main()
