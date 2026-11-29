#!/usr/bin/env python3
"""High-order group-averaged window-occupancy moments for certified Singer sets.

For a Singer set D in Z_v (v = q^2+q+1, k = q+1) the joint law of (u, a) with u a
unit and a a window start has falling-factorial moments

    F_j = E[(N_a)_j],     N_a = |uD cap {a, ..., a+r-1}|,

computed here in exact integer arithmetic: the histogram of N_a is accumulated over
every unit u and every window start a, and the moments are read off the histogram.
Nothing is sampled.

Output rows use the same schema as moments_16_31.json so that degree_ladder.py reads
them unchanged.

Usage:  python3 high_moments.py --q 25 --q 49 --J 20 --tmax 10 --out moments_hi.json
"""
from __future__ import annotations
import argparse, json, math, time
from fractions import Fraction as Fr
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE.parent.parent / 'D_constructions' / 'constructions256.json'


def singer_row(q):
    for row in json.loads(SRC.read_text()):
        if row['q'] == q and row.get('original_D'):
            return row
    raise SystemExit(f'no certified Singer row for q={q}')


def moments_for(D, v, k, r, J):
    """Exact histogram of N_a over all (u, a). Returns (hist, samples, units)."""
    hist = np.zeros(k + 1, dtype=np.int64)
    units = [u for u in range(1, v) if math.gcd(u, v) == 1]
    idx = np.array(D, dtype=np.int64)
    ar = np.arange(v)
    for u in units:
        ind = np.zeros(2 * v, dtype=np.int64)
        ind[(idx * u) % v] = 1
        ind[v:] = ind[:v]
        cs = np.concatenate(([0], np.cumsum(ind)))
        n = cs[ar + r] - cs[ar]
        hist += np.bincount(n, minlength=k + 1)
    return hist, v * len(units), len(units)


def row_for(D, v, k, r, t, J, hist, samples, units):
    F = [samples]
    for j in range(1, J + 1):
        s = 0
        for n in range(j, k + 1):
            if hist[n]:
                f = 1
                for i in range(j):
                    f *= (n - i)
                s += int(hist[n]) * f
        F.append(s)
    frac = [str(Fr(x, samples)) for x in F]
    lam = Fr(F[1], samples)
    return {'q': None, 'v': v, 'k': k, 'units': units, 't': t, 'r': r,
            'samples': samples,
            'lambda': str(lam),
            'zero_fraction': str(Fr(int(hist[0]), samples)),
            'factorial_moments': frac,
            'poisson_ratios': [str(Fr(F[j], samples) / lam ** j) for j in range(1, J + 1)],
            'per_image_M3_minmax': None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--q', type=int, action='append', required=True)
    ap.add_argument('--J', type=int, default=20)
    ap.add_argument('--tmax', type=int, default=10)
    ap.add_argument('--out', default='moments_hi.json')
    a = ap.parse_args()
    out = []
    for q in a.q:
        row = singer_row(q)
        D, v, k = row['original_D'], row['period'], row['size']
        assert v == q * q + q + 1 and k == q + 1, (q, v, k)
        # every nonzero difference exactly once: certified input, rechecked cheaply
        diffs = {(x - y) % v for x in D for y in D if x != y}
        assert len(diffs) == v - 1, 'input is not a planar difference set'
        for t in range(1, a.tmax + 1):
            r = t * q
            if r > (v + 1) // 2:
                break
            t0 = time.time()
            hist, samples, units = moments_for(D, v, k, r, a.J)
            assert int(hist.sum()) == samples
            rr = row_for(D, v, k, r, t, a.J, hist, samples, units)
            rr['q'] = q
            if rr['zero_fraction'] == '0':
                print(f'  q={q:4d} t={t} r={r:5d}  Pr(N=0)=0  (no empty window at this r)', flush=True)
            else:
                out.append(rr)
                print(f'  q={q:4d} t={t} r={r:5d}  lam={float(Fr(rr["lambda"])):.4f} '
                      f'Pr0={rr["zero_fraction"]}  [{time.time()-t0:.1f}s]', flush=True)
    Path(a.out).write_text(json.dumps({'source': str(SRC), 'rows': out}, indent=1))
    print(f'wrote {a.out}: {len(out)} rows')


if __name__ == '__main__':
    main()
