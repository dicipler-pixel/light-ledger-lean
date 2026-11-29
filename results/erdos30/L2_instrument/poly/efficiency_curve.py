#!/usr/bin/env python3
"""How the ladder's certificate efficiency eff(m) = value(m)/Pr(N=0) rises with degree.

For every cell with t in [4,8] (and any q), compute value(m) exactly for m = m*, m*+1, ...
until it reaches Pr(N=0) (saturation) or a degree cap, and report for each cell
  m(1/2), m(3/4), m(0.9)  = least degree with eff at least that,
  m_c                     = first degree with value exactly Pr(N=0).
All exact rationals; the LP is solved on the reduced node set and every constraint
n = 1..k is rechecked (ladder_fast.cert_exact).

Usage: python3 efficiency_curve.py --out efficiency.json [--tmin 4 --tmax 8]
"""
from __future__ import annotations
import argparse, json, time
from fractions import Fraction as Fr
from pathlib import Path
import ladder_fast as L

HERE = Path(__file__).resolve().parent


def load_best():
    rows = []
    for fn in ('moments_hi_25.json', 'moments_hi_a.json', 'moments_hi_b.json',
               'moments_hi_c.json', 'moments_hi_256.json',
               'moments_16_31.json', 'moments_32_81.json', 'moments_small.json'):
        try:
            rows += json.loads((HERE / fn).read_text())['rows']
        except FileNotFoundError:
            pass
    best = {}
    for r in rows:
        key = (r['q'], r['t'])
        if key not in best or len(r['factorial_moments']) > len(best[key]['factorial_moments']):
            best[key] = r
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tmin', type=int, default=4)
    ap.add_argument('--tmax', type=int, default=8)
    ap.add_argument('--cap', type=int, default=26)
    ap.add_argument('--out', default='efficiency.json')
    a = ap.parse_args()
    surface = {}
    for fn in ('exact_surface_all.json', 'surface_256.json'):
        try:
            for x in json.loads((HERE / fn).read_text()):
                surface[(x['q'], x['t'])] = x
        except FileNotFoundError:
            pass
    best = load_best()
    out = []
    print(f"{'q':>5} {'t':>2} {'m*':>3} {'P0':>10} " + ' '.join(f"{'eff@+'+str(d):>9}" for d in range(0, 5)) + f" {'m(1/2)':>7} {'m(3/4)':>7} {'m(.9)':>6} {'m_c':>4}")
    for key in sorted(best):
        q, t = key
        if not (a.tmin <= t <= a.tmax):
            continue
        rec = best[key]
        s = surface.get(key)
        if s is None or s.get('m_star') is None:
            continue
        p0 = Fr(rec['zero_fraction'])
        if p0 == 0:
            continue
        ms = s['m_star']
        cap = min(a.cap, len(rec['factorial_moments']) - 1)
        val = {}
        for m in range(ms, cap + 1):
            v = L.cert_exact(rec, m)
            if v is None:
                break
            val[m] = v
            if v >= p0:
                break
        if not val:
            continue
        eff = {m: v / p0 for m, v in val.items()}
        def least(th):
            for m in sorted(eff):
                if eff[m] >= th:
                    return m
            return None
        mc = next((m for m in sorted(eff) if eff[m] == 1), None)
        row = {'q': q, 't': t, 'm_star': ms, 'p0': str(p0),
               'eff': {str(m): str(e) for m, e in eff.items()},
               'm_half': least(Fr(1, 2)), 'm_three_quarter': least(Fr(3, 4)),
               'm_nine_tenths': least(Fr(9, 10)), 'm_sat': mc}
        out.append(row)
        show = ' '.join(f"{float(eff.get(ms+d, Fr(-1))):>9.4f}" if (ms+d) in eff else f"{'-':>9}"
                        for d in range(0, 5))
        print(f"{q:>5} {t:>2} {ms:>3} {str(p0)[:10]:>10} {show} {str(row['m_half']):>7} "
              f"{str(row['m_three_quarter']):>7} {str(row['m_nine_tenths']):>6} {str(mc):>4}", flush=True)
        Path(a.out).write_text(json.dumps(out, indent=1))
    print('wrote', a.out, len(out), 'cells')


if __name__ == '__main__':
    main()
