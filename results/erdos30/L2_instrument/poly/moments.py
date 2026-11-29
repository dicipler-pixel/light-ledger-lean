#!/usr/bin/env python3
"""Exact window-occupancy factorial moments for certified Singer sets.

Only integer arithmetic enters sets, windows, histograms, and moments.
For a fixed unit image E and r, N_a counts E in {a,...,a+r-1} mod v.
M_j = sum_a (N_a)_j, where (n)_j=n(n-1)...(n-j+1).
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path


def image_moments(D: list[int], v: int, r: int, J: int):
    mark = [False] * v
    for d in D:
        mark[d] = True
    n = sum(mark[:r])
    hist = [0] * (len(D) + 1)
    a = sorted(D)
    gaps = [(a[(i + 1) % len(a)] - a[i]) % v for i in range(len(a))]
    zero_formula = sum(max(0, g - r) for g in gaps)
    out = [0] * (J + 1)
    for start in range(v):
        hist[n] += 1
        if start + 1 < v:
            n -= int(mark[start])
            n += int(mark[(start + r) % v])
    assert sum(hist) == v
    assert hist[0] == zero_formula, (hist[0], zero_formula)
    for n, mult in enumerate(hist):
        falling = 1
        out[0] += mult
        for j in range(1, J + 1):
            falling *= n - j + 1
            if falling:
                out[j] += mult * falling
            else:
                # Every later falling factorial is also zero.
                break
    return hist, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--qmax', type=int, default=16)
    ap.add_argument('--q', type=int, action='append')
    ap.add_argument('--tmax', type=int, default=6)
    ap.add_argument('--J', type=int, default=8)
    ap.add_argument('--source', default='../../../results/erdos30/D_constructions/constructions256.json')
    ap.add_argument('--out', default='moments.json')
    args = ap.parse_args()
    source = Path(args.source)
    rows = json.loads(source.read_text())
    wanted = set(args.q) if args.q else None
    report = {'source': str(source), 'rows': []}
    for row in rows:
        q = row['q']
        if not row['construction'].startswith('Singer'):
            continue
        if wanted is not None and q not in wanted:
            continue
        if wanted is None and q > args.qmax:
            continue
        D0 = row['original_D']
        v, k = row['period'], row['size']
        assert v == q*q + q + 1 and k == q + 1
        # Replay the perfect difference certificate for this base set.
        differences = {(a-b) % v for a in D0 for b in D0 if a != b}
        assert differences == set(range(1, v))
        units = [u for u in range(1, v) if math.gcd(u, v) == 1]
        aggregate = {t: [0] * (args.J + 1) for t in range(1, args.tmax + 1)}
        zeros = {t: 0 for t in range(1, args.tmax + 1)}
        ranges = {t: {'min': [None] * (args.J + 1), 'max': [None] * (args.J + 1)} for t in range(1, args.tmax + 1)}
        for u in units:
            E = [(u*d) % v for d in D0]
            for t in range(1, args.tmax + 1):
                r = t*q
                assert 2*r - 1 < v
                hist, mom = image_moments(E, v, r, args.J)
                assert mom[1] == k*r
                assert mom[2] == r*(r-1), (q, u, r, mom[:3])
                zeros[t] += hist[0]
                for j in range(args.J + 1):
                    aggregate[t][j] += mom[j]
                    z = ranges[t]
                    z['min'][j] = mom[j] if z['min'][j] is None else min(z['min'][j], mom[j])
                    z['max'][j] = mom[j] if z['max'][j] is None else max(z['max'][j], mom[j])
        denominator = len(units) * v
        for t in range(1, args.tmax + 1):
            r = t*q
            lam = Fraction(k*r, v)
            moments = [Fraction(x, denominator) for x in aggregate[t]]
            rec = {
                'q': q, 'v': v, 'k': k, 'units': len(units), 't': t, 'r': r,
                'samples': denominator,
                'lambda': str(lam),
                'zero_fraction': str(Fraction(zeros[t], denominator)),
                'factorial_moments': [str(x) for x in moments],
                'poisson_ratios': [None] + [float(moments[j] / lam**j) if lam else None for j in range(1, args.J + 1)],
                'per_image_M3_minmax': [str(Fraction(ranges[t]['min'][3], v)), str(Fraction(ranges[t]['max'][3], v))],
            }
            report['rows'].append(rec)
            print('q', q, 't', t, 'units', len(units), 'zero', rec['zero_fraction'],
                  'ratios', ['%.5g' % x for x in rec['poisson_ratios'][1:]], flush=True)
    Path(args.out).write_text(json.dumps(report, indent=2) + '\n')


if __name__ == '__main__':
    main()
