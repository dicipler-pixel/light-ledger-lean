#!/usr/bin/env python3
"""Exact group-averaged falling-factorial moments for certified Singer sets.

F_j(q,r) = E_{u,a}[(N_a)_j],  N_a = |uD cap {a,...,a+r-1}|,
averaged over all units u (mod v) and all window starts a (mod v).

For one image E the vector (N_a)_{a in Z_v} is a circular sliding window
count; its histogram over a is all we need, because
    M_j := sum_a (N_a)_j = sum_n hist[n] * (n)_j .
So per (image, r) we do one O(v) numpy subtraction and one bincount, and the
moment sums are then big-integer arithmetic on the (k+1)-entry histogram.

Usage:
  python3 moments_fast.py --qmax 128 --tmax 10 --J 20 --out moments_q128.json
"""
from __future__ import annotations
import argparse, json, math, time
from fractions import Fraction
from pathlib import Path
import numpy as np

SRC = Path('../../../results/erdos30/D_constructions/constructions256.json')


def falling_table(k, J):
    """fall[j][n] = (n)_j for n=0..k, j=0..J (exact ints)."""
    fall = [[0] * (k + 1) for _ in range(J + 1)]
    for n in range(k + 1):
        p = 1
        fall[0][n] = 1
        for j in range(1, min(J, n) + 1):
            p *= n - j + 1
            fall[j][n] = p
    return fall


def units_of(v):
    return [u for u in range(1, v) if math.gcd(u, v) == 1]


def image_histogram(marks, v, r, k):
    """Histogram of a |-> |marks cap [a,a+r-1]| over all v starts, exact counts."""
    dbl = np.concatenate([marks, marks])
    S = np.concatenate(([0], np.cumsum(dbl)))
    N = S[r:r + v] - S[0:v]
    return np.bincount(N, minlength=k + 1)


def process(q, D0, v, k, tmax, J, fold=True, check_reflection=False):
    units = units_of(v)
    if fold:
        units = sorted({min(u, v - u) for u in units})
    fall = falling_table(k, J)
    assert len(D0) == k and v == q * q + q + 1
    out = {}
    for t in range(1, tmax + 1):
        r = t * q
        if 2 * r - 1 >= v:
            break
        total = np.zeros(k + 1, dtype=np.int64)
        nimg = 0
        refl_ok = True
        for u in units:
            E = (np.array(D0, dtype=np.int64) * u) % v
            marks = np.zeros(v, dtype=np.int8)
            marks[E] = 1
            h = image_histogram(marks, v, r, k)
            total += h
            nimg += 1
            if check_reflection and refl_ok:
                E2 = (-E) % v
                m2 = np.zeros(v, dtype=np.int8)
                m2[E2] = 1
                refl_ok = bool(np.array_equal(h, image_histogram(m2, v, r, k)))
        weight = (2 if fold else 1)   # reflected images -uD give identical histograms
        denom = weight * nimg * v      # number of (u,a) pairs counted
        total = [weight * int(x) for x in total]   # full-group histogram counts
        assert sum(total) == denom
        assert sum(total[n] * n for n in range(k + 1)) == weight * nimg * k * r
        assert sum(total[n] * n * (n - 1) for n in range(k + 1)) == weight * nimg * r * (r - 1)
        F = [Fraction(0)] * (J + 1)
        for n in range(k + 1):
            hn = total[n]
            if hn == 0:
                continue
            for j in range(J + 1):
                fj = fall[j][n]
                if fj:
                    F[j] += hn * fj
        F = [Fraction(x, denom) for x in F]
        out[r] = {
            'q': q, 'v': v, 'k': k, 't': t, 'r': r, 'tmax_used': tmax,
            'images': nimg * weight, 'samples': denom,
            'lambda': str(F[1]),
            'zero_fraction': str(Fraction(total[0], denom)),
            'factorial_moments': [str(x) for x in F],
            'histogram': total,
            'reflection_ok': refl_ok if check_reflection else None,
        }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--qmax', type=int, default=128)
    ap.add_argument('--q', type=int, action='append')
    ap.add_argument('--tmax', type=int, default=10)
    ap.add_argument('--J', type=int, default=20)
    ap.add_argument('--out', default='moments_fast.json')
    ap.add_argument('--check-reflection', action='store_true')
    args = ap.parse_args()
    rows = json.loads(SRC.read_text())
    wanted = set(args.q) if args.q else None
    report = {'source': str(SRC), 'J': args.J, 'rows': []}
    t0 = time.time()
    for row in rows:
        if not row['construction'].startswith('Singer'):
            continue
        q = row['q']
        if wanted is not None and q not in wanted:
            continue
        if wanted is None and q > args.qmax:
            continue
        v, k = row['period'], row['size']
        D0 = sorted(row['original_D'])
        diffs = set()
        for a in D0:
            for b in D0:
                if a != b:
                    diffs.add((a - b) % v)
        assert diffs == set(range(1, v)), q
        tt = time.time()
        res = process(q, D0, v, k, args.tmax, args.J, check_reflection=args.check_reflection)
        for r in sorted(res):
            rec = res[r]
            report['rows'].append(rec)
            print('q=%-4d t=%-2d r=%-5d imgs=%-6d lam=%-12.6f zero=%s' % (
                q, rec['t'], r, rec['images'], float(Fraction(rec['lambda'])), rec['zero_fraction']),
                '%.1fs' % (time.time() - tt), flush=True)
    Path(args.out).write_text(json.dumps(report, indent=1) + '\n')
    print('total %.1fs ->' % (time.time() - t0), args.out)


if __name__ == '__main__':
    main()
