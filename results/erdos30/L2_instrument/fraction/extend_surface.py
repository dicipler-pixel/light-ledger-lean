#!/usr/bin/env python3
"""Extend the (I)/(II) surface to q > 81: exact lambda_r, Var W_r, F, B*, and the
two-moment bound, plus the model's lambda and Var at identical (q,r).
Usage: python3 -B extend_surface.py q1 q2 ...   (Singer sets from constructions256.json)
Exact arithmetic; own gap enumeration (no import from m1/m4 code)."""
import json, math, sys, time
from fractions import Fraction as Fr
from collections import Counter
from model_gapcount import model_moments

DATA = '/workspace/nucleus/work/projects/p-53201fa78a4546d781a31ed3f7a486be/repo/results/erdos30/D_constructions/constructions256.json'


def singer(q):
    for rec in json.load(open(DATA)):
        if rec['q'] == q and rec['construction'].startswith('Singer'):
            return rec['period'], sorted(rec['original_D'])
    raise KeyError(q)


def units(v):
    return [u for u in range(1, v) if math.gcd(u, v) == 1]


def wcounts(D, v, r):
    c = Counter()
    D = list(D)
    for u in units(v):
        a = sorted((u * d) % v for d in D)
        w = 0
        for i in range(len(a) - 1):
            if a[i + 1] - a[i] >= r:
                w += 1
        if a[0] + v - a[-1] >= r:
            w += 1
        c[w] += 1
    return c


def bstar(c):
    total = sum(c.values()); sw = sum(w * n for w, n in c.items())
    lam = Fr(sw, total); tot = Fr(0)
    for j in range(0, max(c) + 2):
        tot += abs(Fr(sum(n for w, n in c.items() if w + 1 <= j), total)
                   - Fr(sum(w * n for w, n in c.items() if w <= j), sw))
    var = Fr(sum(w * w * n for w, n in c.items()), total) - lam * lam
    return lam, var, tot


def main():
    qs = [int(x) for x in sys.argv[1:]] or [101, 121]
    out = []
    for q in qs:
        t0 = time.time()
        v, D = singer(q); k = len(D)
        for c in (0.5, 1.0):
            r = max(1, round(c * k * math.log(k)))
            cnt = wcounts(D, v, r)
            lam, var, B = bstar(cnt)
            F = 1 - Fr(cnt.get(0, 0), sum(cnt.values()))
            cs = lam * lam / (lam * lam + var)
            mlam, mvar = model_moments(v, k, r)
            out.append(dict(q=q, k=k, v=v, r=r, c=c, lam=str(lam), var=str(var), F=str(F),
                            B=str(B), cs=str(cs), mlam=str(mlam), mvar=str(mvar),
                            counts={str(w): n for w, n in sorted(cnt.items())}))
            print('q=%3d k=%3d v=%6d r=%5d c=%.1f  lam=%9s(%7.4f)  Var/lam=%6.4f  F=%.4f  '
                  'CS=%.4f  B*=%.4f  lam_model=%.4f  VarM/lamM=%.3f'
                  % (q, k, v, r, c, lam, float(lam), float(var / lam), float(F), float(cs),
                     float(B), float(mlam), float(mvar / mlam)), flush=True)
        print('   q=%d took %.1f s' % (q, time.time() - t0), flush=True)
    json.dump(out, open('extend_surface.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
