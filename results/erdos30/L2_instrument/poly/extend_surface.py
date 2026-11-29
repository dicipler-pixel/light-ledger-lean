#!/usr/bin/env python3
"""Past q = 128: the all-degree m* surface and the (I)-relevant lambda table.

Reads moments_hi_256.json (collapse_moments.py), runs the exact dual-certified ladder
(ladder_fast.py) on every row, and prints
  * m* against 2t-1, with both exact witnesses on every decided cell;
  * lambda_r at r = round(c q log q) for c in {0.5, 1.0, 1.5}, which is exactly the
    quantity (I) needs: lambda_r >= lambda_0 uniformly in q.

Usage: python3 extend_surface.py --moments moments_hi_256.json --out surface_256.json
"""
from __future__ import annotations
import argparse, json, math
from fractions import Fraction as Fr
from pathlib import Path
import ladder_fast as L

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--moments', default='moments_hi_256.json')
    ap.add_argument('--out', default='surface_256.json')
    a = ap.parse_args()
    rows = json.loads(Path(a.moments).read_text())['rows']
    out = []
    for rec in rows:
        r = L.run(rec, 26)
        out.append(r)
        print(f"q={r['q']:4d} t={r['t']:2d} m*={r['m_star']} 2t-1={2*r['t']-1} "
              f"{'ok' if r['m_star']==2*r['t']-1 else 'DEVIATION'} {r.get('note','')}", flush=True)
        Path(a.out).write_text(json.dumps(out, indent=1))
    dec = [x for x in out if x['m_star'] is not None]
    print(f"\n{len(dec)} of {len(out)} cells decided")
    if dec:
        from collections import Counter
        print('deviations from 2t-1:', dict(sorted(Counter(x['m_star']-(2*x['t']-1) for x in dec).items())))
    print("\nlambda at r = round(c q log q), the quantity (I) needs:")
    for x in dec:
        q = x['q']; lam = float(Fr(x['lambda']))
        for c in (0.5, 1.0, 1.5):
            rr = round(c*q*math.log(q))
            if rr == x['r']:
                print(f"  q={q:4d} c={c} r={rr} lambda={lam:.4f}")

if __name__ == '__main__':
    main()
