#!/usr/bin/env python3
"""Exact group-averaged occupancy moments using the multiplier-orbit collapse.

Every unit image uD has exactly |Stab| = 3m preimages in (Z/v)^*, so the average over
the phi(v) units equals the average over the phi(v)/(3m) DISTINCT images.  Enumerating
images instead of units is a factor 3m saving, which is what makes q up to 256 cheap
(q=256: 36000 units -> 1500 images).

The window-count histogram is built from the 2k event positions where N_a changes
(a mark leaving at a = x, a mark entering at a = x-r+1), so each image costs
O(k log k) instead of O(v).

Verified against the earlier unit-by-unit code on q=16,25 before use.

Usage: python3 collapse_moments.py --q 131 --q 256 --J 24 --tmax 10 --out moments_hi_256.json
"""
from __future__ import annotations
import argparse, json, math, time
from fractions import Fraction as Fr
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE.parent.parent / 'D_constructions' / 'constructions256.json'


def singer(q):
    for r in json.loads(SRC.read_text()):
        if r['q'] == q and r.get('original_D'):
            return r
    raise SystemExit(f'no Singer row for q={q}')


def hist_for_image(marks, v, k, r):
    """Histogram of N_a over a in Z_v for one image: O(k log k).

    N_a = #{x in D : a <= x <= a+r-1} (mod v).  N changes only at
    a = (x+1) mod v (mark x leaves the window) and a = (x-r+1) mod v (mark x enters).
    The delta at a = 0 is already inside N_0, so it is not applied again.
    """
    N = sum(1 for x in marks if x < r)
    delta = {}
    for x in marks:
        p = (x + 1) % v
        delta[p] = delta.get(p, 0) - 1
        p = (x - r + 1) % v
        delta[p] = delta.get(p, 0) + 1
    hist = {}
    prev = 0
    for a in sorted(p for p in delta if p != 0):
        if a > prev:
            hist[N] = hist.get(N, 0) + (a - prev)
        N += delta[a]
        prev = a
    if prev < v:
        hist[N] = hist.get(N, 0) + (v - prev)
    return hist


def run(q, J, tmax):
    row = singer(q)
    D, v, k, p, m = row['original_D'], row['period'], row['size'], row['p'], row['m']
    assert v == q*q + q + 1 and k == q + 1
    units = [u for u in range(1, v) if math.gcd(u, v) == 1]
    seen = {}
    for u in units:
        img = frozenset((u*d) % v for d in D)
        seen.setdefault(img, 0)
        seen[img] += 1
    counts = set(seen.values())
    assert len(counts) == 1, ('preimage counts differ', sorted(counts)[:5])
    mult = counts.pop()
    assert mult == 3*m, (mult, 3*m)
    images = [sorted(img) for img in seen]
    out = []
    for t in range(1, tmax+1):
        r = t*q
        if r > (v+1)//2:
            break
        tot = {}
        t0 = time.time()
        for marks in images:
            h = hist_for_image(marks, v, k, r)
            for n_, c in h.items():
                tot[n_] = tot.get(n_, 0) + c
        assert sum(tot.values()) == v*len(images)
        samples = v*len(images)
        F = [samples]
        for j in range(1, J+1):
            s = 0
            for n_, c in tot.items():
                if n_ >= j:
                    f = 1
                    for i in range(j):
                        f *= (n_-i)
                    s += c*f
            F.append(s)
        lam = Fr(F[1], samples)
        rec = {'q': q, 'v': v, 'k': k, 'units': len(units), 'images': len(images),
               'mult': mult, 't': t, 'r': r, 'samples': samples,
               'lambda': str(lam), 'zero_fraction': str(Fr(tot.get(0, 0), samples)),
               'factorial_moments': [str(Fr(x, samples)) for x in F],
               'seconds': round(time.time()-t0, 2)}
        if rec['zero_fraction'] == '0':
            print(f"  q={q:4d} t={t} r={r:5d}  Pr(N=0)=0  (images={len(images)}); "
                  f"monotone in r, stopping this q", flush=True)
            break
        else:
            out.append(rec)
            print(f"  q={q:4d} t={t} r={r:5d} lam={float(lam):.4f} Pr0={rec['zero_fraction']} "
                  f"images={len(images)} [{rec['seconds']}s]", flush=True)
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--q', type=int, action='append', required=True)
    ap.add_argument('--J', type=int, default=24)
    ap.add_argument('--tmax', type=int, default=10)
    ap.add_argument('--out', default='moments_hi_256.json')
    a = ap.parse_args()
    rows = []
    for q in a.q:
        rows += run(q, a.J, a.tmax)
    Path(a.out).write_text(json.dumps({'rows': rows}, indent=1))
    print('wrote', a.out, len(rows), 'rows')
