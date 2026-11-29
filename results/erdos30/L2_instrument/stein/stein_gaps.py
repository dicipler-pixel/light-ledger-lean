#!/usr/bin/env python3
"""Exact maximal-gap law and optimal scalar size-bias cost for Singer units.

All counts, probabilities and B* are integer/Fraction computations. The only
floating point output is the explicitly analytic Poisson factor exp(-lambda).
"""
from __future__ import annotations
import argparse, json, math
from collections import Counter
from fractions import Fraction


def units(v):
    return [u for u in range(1, v) if math.gcd(u, v) == 1]


def gap_law(D, v, r):
    counts = Counter()
    maxima = []
    profiles = {}
    for u in units(v):
        a = sorted((u*d) % v for d in D)
        g = [(a[(i+1) % len(a)]-a[i]) % v for i in range(len(a))]
        assert len(g) == len(a) and sum(g) == v and min(g) >= 1
        w = sum(x >= r for x in g)
        counts[w] += 1
        maxima.append(max(g))
        profiles[u] = g
    return counts, maxima, profiles


def optimal_cost(counts):
    """W_1(W+1,W^s), summed over integer CDF levels; exact fractions."""
    total = sum(counts.values())
    sw = sum(w*n for w, n in counts.items())
    if sw == 0:
        return Fraction(0), Fraction(1), Fraction(0), None
    lam = Fraction(sw, total)
    ans = Fraction(0)
    for j in range(max(counts)+2):
        fx = Fraction(sum(n for w, n in counts.items() if w+1 <= j), total)
        fy = Fraction(sum(w*n for w, n in counts.items() if w <= j), sw)
        ans += abs(fx-fy)
    # A second formula uses the comonotone coupling and catches off-by-one errors.
    mean = lam
    second = Fraction(sum(w*w*n for w, n in counts.items()), total)
    var_over_lambda = second/lam-mean
    pp, qq, J = Fraction(0), Fraction(0), Fraction(0)
    for w in sorted(counts):
        pn = Fraction(counts[w], total)
        qn = Fraction(w*counts[w], sw)
        J += max(Fraction(0), min(pp+pn, qq+qn)-max(pp, qq))
        pp += pn
        qq += qn
    assert pp == qq == 1
    other = var_over_lambda-1+2*J
    assert ans == other, (ans, other)
    p0 = Fraction(counts.get(0, 0), total)
    return lam, p0, second-lam*lam, ans


def row_for_threshold(D, v, q, r):
    counts, maxima, _ = gap_law(D, v, r)
    lam, p0, variance, cost = optimal_cost(counts)
    positive = 1-p0
    degenerate = cost is None
    poisson_factor = 1-math.exp(-float(lam))
    lower = None if degenerate else poisson_factor*max(0.0, 1-float(cost))
    return {
        'q': q, 'v': v, 'k': len(D), 'units': sum(counts.values()), 'r': r,
        'W_counts': {str(w): n for w, n in sorted(counts.items())},
        'lambda': str(lam), 'P_W_zero': str(p0), 'P_W_positive': str(positive),
        'Var_W': str(variance), 'B_star': None if degenerate else str(cost),
        'lambda_float': float(lam), 'P_W_positive_float': float(positive),
        'Var_over_lambda_float': None if degenerate else float(variance/lam),
        'B_star_float': None if degenerate else float(cost),
        'analytic_stein_lower_float': lower,
        'group_max_gap': max(maxima), 'group_min_gap_max': min(maxima),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default='../../../results/erdos30/D_constructions/constructions256.json')
    ap.add_argument('--qmax', type=int, default=31)
    ap.add_argument('--out', default='stein_gaps_results.json')
    args = ap.parse_args()
    data = json.load(open(args.data))
    rows = []
    for rec in data:
        if not rec['construction'].startswith('Singer') or rec['q'] > args.qmax:
            continue
        q, v, D = rec['q'], rec['period'], rec['original_D']
        k = len(D)
        thresholds = sorted(set([t*k for t in range(1, 9)] +
                                [max(1, round(c*k*math.log(k))) for c in (0.5, 1.0, 1.5, 2.0)]))
        for r in thresholds:
            rows.append(row_for_threshold(D, v, q, r))
        print('q', q, 'k', k, 'units', sum(1 for u in range(1, v) if math.gcd(u, v) == 1),
              'last B*', rows[-1]['B_star_float'], flush=True)
    json.dump({'source': args.data, 'definition': 'W_r counts circular gaps g>=r; B_star=W_1(W_r+1,W_r^s)',
               'rows': rows}, open(args.out, 'w'), indent=2)
    print('wrote', args.out, 'rows', len(rows))

if __name__ == '__main__':
    main()
