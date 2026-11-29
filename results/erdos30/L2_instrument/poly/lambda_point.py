#!/usr/bin/env python3
"""The exact gap-count mean lambda_r = v(Pr(N=0;r-1) - Pr(N=0;r)) at r = t*q.

Pr(N=0) at r = tq is already tabulated; this computes the one missing row r = tq-1
per (q,t) and returns lambda exactly.  This is the quantity (I) is about: a uniform
lower bound on it at r = c q log q.

Usage: python3 lambda_point.py --moments moments_hi_256.json --c 0.5 --c 1.0
"""
from __future__ import annotations
import argparse, json, math
from fractions import Fraction as Fr
from pathlib import Path
import collapse_moments as CM

HERE = Path(__file__).resolve().parent


def pr_zero(q, r):
    row = CM.singer(q)
    D, v, k = row['original_D'], row['period'], row['size']
    seen = set()
    tot = 0
    n = 0
    for u in range(1, v):
        if math.gcd(u, v) != 1:
            continue
        img = frozenset((u*d) % v for d in D)
        if img in seen:
            continue
        seen.add(img)
        h = CM.hist_for_image(sorted(img), v, k, r)
        tot += h.get(0, 0)
        n += v
    return Fr(tot, n), len(seen)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--moments', default='moments_hi_256.json')
    ap.add_argument('--c', type=float, action='append', required=True)
    ap.add_argument('--out', default='lambda_point.json')
    a = ap.parse_args()
    rows = json.loads(Path(a.moments).read_text())['rows']
    have = {(x['q'], x['t']): Fr(x['zero_fraction']) for x in rows}
    qs = sorted({x['q'] for x in rows})
    out = []
    print(f"{'c':>4} {'q':>5} {'t':>3} {'lambda_r':>12}")
    for c in a.c:
        vals = []
        for q in qs:
            t = round(c * math.log(q))
            if (q, t) not in have:
                continue
            P_t = have[(q, t)]
            # lambda_r = v(Pr0(r-1) - Pr0(r)) with r = t*q, so r-1 = t*q-1.
            # The tabulated row t-1 is at r = (t-1)*q, which is the WRONG point: reusing
            # it multiplies the answer by q.
            P_prev, _ = pr_zero(q, t * q - 1)
            v = q*q + q + 1
            lam = v * (P_prev - P_t)
            vals.append((q, t, lam))
            print(f"{c:>4} {q:>5} {t:>3} {float(lam):>12.5f}", flush=True)
            out.append({'c': c, 'q': q, 't': t, 'r': t*q, 'lambda': str(lam)})
        if vals:
            lo = min(vals, key=lambda z: z[2])
            print(f"  c={c}: min lambda_r = {float(lo[2]):.5f} at q={lo[0]} (t={lo[1]}); "
                  f"{len(vals)} q values\n")
    Path(a.out).write_text(json.dumps(out, indent=1))
