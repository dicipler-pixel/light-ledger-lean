#!/usr/bin/env python3
"""X = E[H^2 - sum h_i^2] at the prize window, with its multi-arc structure.

For each image uD and window length r: h_i = (g_i - r)_+, H = sum h_i, arcs = #{i : h_i > 0}.
Then X = E[H^2] - E[sum h_i^2] = 2 E[sum_{i<j} h_i h_j], A = E H, and
T = E[sum_i (g_i-2r)_+((g_i-2r)_+ + 1)]  (since T = 2v sum_{s>=2r} p_s).

Reports, at r = round(c q log q): X/A^2, T/A^2, the number of images carrying 2 or more
arcs, and for those the distances between the arc pairs that carry the mass.

Usage: python3 x_multiarc.py --c 0.5 --c 1.0 --q 25 --q 64 --q 256
"""
from __future__ import annotations
import argparse, math, json
from fractions import Fraction as Fr
from pathlib import Path
import collapse_moments as CM

HERE = Path(__file__).resolve().parent


def run(q, c):
    row = CM.singer(q)
    D, v, k = row['original_D'], row['period'], row['size']
    r = round(c * q * math.log(q))
    seen = set()
    n = 0
    sH = 0          # sum of H
    sH2 = 0         # sum of H^2
    ssh2 = 0        # sum of sum h_i^2
    sT = 0          # sum of the T term per image
    multi = 0       # images with >= 2 arcs
    pairs = []      # (h_i h_j, distance in marks between the arcs) for multi-arc images
    for u in range(1, v):
        if math.gcd(u, v) != 1:
            continue
        img = frozenset((u*d) % v for d in D)
        if img in seen:
            continue
        seen.add(img)
        n += 1
        marks = sorted(img)
        g = [(marks[(i+1) % k] - marks[i]) % v for i in range(k)]
        h = [max(0, x - r) for x in g]
        H = sum(h)
        sH += H
        sH2 += H*H
        ssh2 += sum(x*x for x in h)
        sT += sum((x-2*r)*(x-2*r+1) for x in (max(0, xx-2*r) for xx in g) if x > 0)
        arcs = [i for i in range(k) if h[i] > 0]
        if len(arcs) >= 2:
            multi += 1
            for a in range(len(arcs)):
                for b in range(a+1, len(arcs)):
                    i, j = arcs[a], arcs[b]
                    pairs.append((h[i]*h[j], min((j-i) % k, (i-j) % k)))
    if sH == 0:
        return None
    A = Fr(sH, n)
    X = Fr(sH2 - ssh2, n)
    T = Fr(sT, n)
    return {'q': q, 'c': c, 'r': r, 'images': n, 'A': str(A), 'X': str(X),
            'X_over_A2': float(X/(A*A)), 'T_over_A2': float(T/(A*A)),
            'multi_arc_images': multi, 'multi_frac': multi/n,
            'pairs': len(pairs)}


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--c', type=float, action='append', required=True)
    ap.add_argument('--q', type=int, action='append', required=True)
    ap.add_argument('--out', default='x_multiarc.json')
    a = ap.parse_args()
    res = []
    print(f"{'c':>5} {'q':>5} {'r':>6} {'images':>7} {'X/A^2':>10} {'T/A^2':>10} {'multi-arc':>10} {'pairs':>7}")
    for c in a.c:
        for q in a.q:
            o = run(q, c)
            if o is None:
                print(f"{c:>5} {q:>5}  (p_r = 0)"); continue
            res.append(o)
            print(f"{c:>5} {q:>5} {o['r']:>6} {o['images']:>7} {o['X_over_A2']:>10.4f} "
                  f"{o['T_over_A2']:>10.4f} {o['multi_arc_images']:>10} {o['pairs']:>7}", flush=True)
    Path(a.out).write_text(json.dumps(res, indent=1))
