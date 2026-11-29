#!/usr/bin/env python3
"""The two eyes of tries 3 and 4, run on Singer and Bose-Chowla cuts at 20 to 60 marks.

The folder's cut lists stop at q = 11 and 13 (12 and 14 marks), so the cuts are built here
from the certified sets: for each unit image, cut the circle at its largest gap, giving a
linear Sidon ruler with k marks and diameter v - (largest gap).

RANK EYE (try 3): for every pair of distances differing by exactly 1, the rank separation
|r1 - r2| where a distance's rank is the number of gaps it spans. Report the share at
separation <= 1 and the median separation.

CROWDING EYE (try 4): at radius rho = round(k^1.5), for pairs of marks whose neighbourhoods
are disjoint with at least 2 marks each, the cross-block ratio |U||V|/|I| against the
cross-distance interval I. Report the mean ratio, the mean slack (1 - ratio) and the
saturated share (ratio >= 1).

Usage: python3 cuts_two_eyes.py --q 19 --q 23 ... --out cuts_eyes.json
"""
from __future__ import annotations
import argparse, json, math
from fractions import Fraction as Fr
from pathlib import Path
import collapse_moments as CM

HERE = Path(__file__).resolve().parent
SRC = HERE.parent.parent / 'D_constructions' / 'constructions256.json'


def bose_row(q):
    for r in json.loads(SRC.read_text()):
        if r['q'] == q and r.get('construction', '').startswith('Bose'):
            return r
    return None


def cuts(q, fam):
    row = CM.singer(q) if fam == 'Singer' else bose_row(q)
    if row is None:
        return []
    D, v, k = row['original_D'], row['period'], row['size']
    seen = set()
    out = []
    for u in range(1, v):
        if math.gcd(u, v) != 1:
            continue
        img = frozenset((u*d) % v for d in D)
        if img in seen:
            continue
        seen.add(img)
        marks = sorted(img)
        gaps = [(marks[(i+1) % k] - marks[i]) % v for i in range(k)]
        i = max(range(k), key=lambda j: gaps[j])
        cut = [(marks[(i+1+t) % k] - marks[(i+1) % k]) % v for t in range(k)]
        out.append(sorted(cut))
    return out


def rank_eye(ruler):
    """share of off-by-one distance pairs at rank separation <= 1, and the median separation."""
    k = len(ruler)
    by = {}
    for i in range(k):
        for j in range(i+1, k):
            d = ruler[j] - ruler[i]
            by.setdefault(d, []).append(j - i)
    seps = []
    for d in by:
        if d+1 in by:
            for r1 in by[d]:
                for r2 in by[d+1]:
                    seps.append(abs(r1-r2))
    if not seps:
        return None
    seps.sort()
    return {'n': len(seps), 'share_le1': sum(1 for s in seps if s <= 1)/len(seps),
            'median': seps[len(seps)//2]}


def crowd_eye(ruler, rho):
    k = len(ruler)
    nb = [[x for x in ruler if abs(x - a) <= rho] for a in ruler]
    ratios = []
    for i in range(k):
        if len(nb[i]) < 2:
            continue
        for j in range(i+1, k):
            if len(nb[j]) < 2:
                continue
            U, V = nb[i], nb[j]
            if U[-1] >= V[0]:      # not disjoint and ordered
                continue
            lo, hi = V[0] - U[-1], V[-1] - U[0]
            size = hi - lo + 1
            if size <= 0:
                continue
            ratios.append(len(U)*len(V)/size)
    if not ratios:
        return None
    return {'n': len(ratios), 'mean': sum(ratios)/len(ratios),
            'slack': sum(1-r for r in ratios)/len(ratios),
            'saturated': sum(1 for r in ratios if r >= 1)/len(ratios)}


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--q', type=int, action='append', required=True)
    ap.add_argument('--out', default='cuts_eyes.json')
    a = ap.parse_args()
    res = []
    print(f"{'fam':>7} {'q':>4} {'k':>3} {'cuts':>5} {'rank share<=1':>14} {'rank med':>9} "
          f"{'crowd mean':>11} {'slack':>7} {'sat':>6}")
    for fam in ('Singer', 'Bose'):
        for q in a.q:
            cs = cuts(q, fam)
            if not cs:
                continue
            k = len(cs[0])
            re_ = [rank_eye(c) for c in cs]
            re_ = [x for x in re_ if x]
            rho = round(k**1.5)
            ce = [crowd_eye(c, rho) for c in cs]
            ce = [x for x in ce if x]
            row = {'fam': fam, 'q': q, 'k': k, 'cuts': len(cs), 'rho': rho}
            if re_:
                row['rank_share_le1'] = sum(x['share_le1']*x['n'] for x in re_)/sum(x['n'] for x in re_)
                row['rank_median'] = sorted(x['median'] for x in re_)[len(re_)//2]
            if ce:
                row['crowd_mean'] = sum(x['mean']*x['n'] for x in ce)/sum(x['n'] for x in ce)
                row['crowd_slack'] = sum(x['slack']*x['n'] for x in ce)/sum(x['n'] for x in ce)
                row['crowd_sat'] = sum(x['saturated']*x['n'] for x in ce)/sum(x['n'] for x in ce)
            res.append(row)
            print(f"{fam:>7} {q:>4} {k:>3} {len(cs):>5} "
                  f"{row.get('rank_share_le1',float('nan')):>14.3f} {row.get('rank_median','-'):>9} "
                  f"{row.get('crowd_mean',float('nan')):>11.4f} {row.get('crowd_slack',float('nan')):>7.4f} "
                  f"{row.get('crowd_sat',float('nan')):>6.3f}", flush=True)
            Path(a.out).write_text(json.dumps(res, indent=1))
