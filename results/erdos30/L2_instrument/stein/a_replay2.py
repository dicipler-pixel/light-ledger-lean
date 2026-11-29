#!/usr/bin/env python3
"""Cross-review of the A lane (degree ladder), B-lane authored, independent of moments.py.
Usage: python3 a_replay2.py 16:4 31:5
"""
import json, math, sys, time
from fractions import Fraction
import numpy as np
from sympy import symbols, Rational, Poly, Eq
from sympy.solvers.simplex import lpmax

DATA = '../../../results/erdos30/D_constructions/constructions256.json'
singer = {r['q']: r for r in json.load(open(DATA)) if r['construction'].startswith('Singer')}


def occ(D, v, r):
    k = len(D); Z = np.zeros(k + 1, dtype=np.int64)
    units = [u for u in range(1, v) if math.gcd(u, v) == 1]
    for u in units:
        ind = np.zeros(v + r, dtype=np.int64)
        for d in D: ind[(u * d) % v] = 1
        ind[v:v + r] = ind[0:r]
        cs = np.concatenate(([0], np.cumsum(ind)))
        N = cs[r:v + r] - cs[0:v]
        assert N.sum() == k * r
        Z += np.bincount(N, minlength=k + 1)[:k + 1]
    return Z, len(units)


def fal(n, j):
    z = 1
    for i in range(j): z *= n - i
    return z


def facts(Z, total, jmax):
    k = len(Z) - 1
    return [Fraction(sum(int(Z[n]) * fal(n, j) for n in range(j, k + 1)), total)
            for j in range(1, min(jmax, k) + 1)]


def maxmass(F, k, m, ys, cache={}):
    if (k, m, tuple(F[:m])) in cache: return cache[(k, m, tuple(F[:m]))]
    cons = [Eq(sum(ys[n - 1] * fal(n, j) for n in range(1, k + 1)),
               Rational(F[j - 1].numerator, F[j - 1].denominator)) for j in range(1, m + 1)]
    cons += [y >= 0 for y in ys]
    val, sol = lpmax(sum(ys), cons)
    r = Fraction(int(val.p), int(val.q))
    cache[(k, m, tuple(F[:m]))] = r
    return r


res = []
for spec in sys.argv[1:]:
    q, t = (int(x) for x in spec.split(':'))
    rec = singer[q]; v, D = rec['period'], rec['original_D']; k = len(D); r = t * q
    t0 = time.time()
    Z, nu = occ(D, v, r); total = nu * v
    assert int(Z.sum()) == total
    p0 = Fraction(int(Z[0]), total)
    F = facts(Z, total, 16)
    ys = symbols('y1:%d' % (k + 1))
    print('q=%d t=%d r=%d k=%d  Pr(N=0)=%s (%.6f)  F_1=%.6f F_2=%.6f F_3=%.6f'
          % (q, t, r, k, p0, float(p0), float(F[0]), float(F[1]), float(F[2])), flush=True)
    mstar = None
    for m in range(1, min(k, 14) + 1):
        val = maxmass(F, k, m, ys)
        print('    m=%-2d maxmass=%-22s = %.8f %s   (%.0fs)'
              % (m, str(val), float(val), 'CERTIFIES' if val < 1 else '', time.time() - t0), flush=True)
        if val < 1: mstar = m; break
    print('  => m*(q=%d,r=%d) = %s   [brief claims 7 for (16,64) and 9 for (31,155)]' % (q, r, mstar))
    res.append({'q': q, 't': t, 'r': r, 'k': k, 'P0': str(p0), 'mstar': mstar})
json.dump(res, open('a_replay_mstar.json', 'w'), indent=1)
