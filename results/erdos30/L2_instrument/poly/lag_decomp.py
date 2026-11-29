#!/usr/bin/env python3
"""Exact lag decomposition of Var(H_{r-1}), the concentration route's object.

For an image uD the void indicator is I_u(a) = 1{the window [a,a+r) misses uD}.  Since a window
inside a single gap arc avoids every mark, I_u is the union over gaps of the intervals
[x_i + 1, x_{i+1} - r] (circular) where g_i > r, and its total mass is sum_i (g_i - r)_+ = H(u).

With B(d) = sum over images of the autocorrelation sum_a I_u(a) I_u(a+d) and pbar = Pr(N=0;r),

    Var(H) = v * sum_d C(d),     C(d) = B(d)/(n v) - pbar^2,

so C(d) is the covariance carried by lag d and the sum is exact.  B is computed by FFT per image
and rounded; the rounding is checked against a direct O(v^2) sum on a small case.

Usage: python3 lag_decomp.py --q 64 --t 4 --q 64 --t 6 --q 256 --t 4
"""
from __future__ import annotations
import argparse, json, math
from fractions import Fraction as Fr
from pathlib import Path
import numpy as np
import collapse_moments as CM

HERE = Path(__file__).resolve().parent


def void_indicator(marks, v, r):
    """Indicator array of windows that avoid all marks, built from the gaps."""
    k = len(marks)
    I = np.zeros(v, dtype=np.int64)
    for i in range(k):
        x = marks[i]
        g = (marks[(i + 1) % k] - x) % v
        if g > r:
            lo = x + 1
            hi = x + g - r              # inclusive
            if hi - lo + 1 >= v:
                I[:] = 1
            elif lo < 0:
                pass
            else:
                if hi < v:
                    I[lo:hi + 1] = 1
                else:
                    I[lo:v] = 1
                    I[0:hi - v + 1] = 1
    return I


def run(q, t, check_direct=False):
    row = CM.singer(q)
    D, v, k = row['original_D'], row['period'], row['size']
    r = t * q
    seen = set()
    B = np.zeros(v, dtype=np.int64)
    n = 0
    sq = 0
    mass = 0
    for u in range(1, v):
        if math.gcd(u, v) != 1:
            continue
        img = frozenset((u*d) % v for d in D)
        if img in seen:
            continue
        seen.add(img)
        marks = sorted(img)
        I = void_indicator(marks, v, r)
        h = int(I.sum())
        mass += h
        sq += h*h
        n += 1
        if check_direct:
            for d in range(v):
                B[d] += int(np.dot(I, np.roll(I, -d)))
        else:
            F = np.fft.rfft(I.astype(float))
            ac = np.fft.irfft(F * np.conj(F), n=v)
            B += np.rint(ac).astype(np.int64)
    pbar = Fr(mass, n*v)
    var = Fr(sq, n) - Fr(mass, n)*Fr(mass, n)
    # C(d) = B(d)/(n v) - pbar^2 ; check that v*sum C == var
    # sum_d C(d) = Var(H)/v, so Var(H) = v * sum_d C(d)
    tot = v*(Fr(int(B.sum()), n*v) - v*pbar*pbar)
    out = {'q': q, 't': t, 'r': r, 'v': v, 'images': n, 'pbar': str(pbar),
           'var': str(var), 'var_from_lags': str(tot), 'ok': var == tot}
    # split by lag: overlapping (|d| < r) vs the rest, counting d and v-d as one lag
    # windows at lag d overlap iff min(d, v-d) < r; d and v-d are separate array entries,
    # so no factor 2 anywhere (the array already holds both directions)
    ov = Fr(0); di = Fr(0)
    for d in range(v):
        C = Fr(int(B[d]), n*v) - pbar*pbar
        if min(d, v - d) < r:
            ov += C
        else:
            di += C
    out['cov_overlap'] = str(ov)
    out['cov_disjoint'] = str(di)
    out['overlap_share'] = float(ov/(ov+di)) if (ov+di) != 0 else None
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--q', type=int, action='append', required=True)
    ap.add_argument('--t', type=int, action='append', required=True)
    ap.add_argument('--out', default='lag_decomp.json')
    a = ap.parse_args()
    pairs = list(zip(a.q, a.t))
    res = []
    # first a direct check on a small case
    chk = run(16, 4, check_direct=True)
    print(f"direct-vs-FFT check at q=16,t=4: Var={float(Fr(chk['var'])):.6f} "
          f"from lags={float(Fr(chk['var_from_lags'])):.6f} ok={chk['ok']}")
    for (q, t) in pairs:
        o = run(q, t)
        res.append(o)
        print(f"q={q:4d} t={t}: Var(H)={float(Fr(o['var'])):.1f}  "
              f"overlap share={o['overlap_share']:.4f}  "
              f"cov_overlap={float(Fr(o['cov_overlap'])):.1f}  "
              f"cov_disjoint={float(Fr(o['cov_disjoint'])):.1f}  ok={o['ok']}", flush=True)
        Path(a.out).write_text(json.dumps(res, indent=1))
    print('wrote', a.out)
