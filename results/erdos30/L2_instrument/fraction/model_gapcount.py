#!/usr/bin/env python3
"""Exact mean and variance of the gap count W_r for the random-subset model,
and a brute-force check of both formulas on small cases.

Model: S is a uniformly random k-subset of Z_v (k distinct uniform points).
For x in S let gap(x) = (next point clockwise) - x, and W_r = #{x in S: gap(x) >= r}.
Then
  P(A_x)      = C(v-r, k-1)/C(v, k),      A_x = {x in S, S cap (x, x+r-1] = empty}
  lambda      = v P(A_x)
  E[W^2]      = v P(A_x) + v (v-2r+1) P(pair),   P(pair)=C(v-2r,k-2)/C(v,k)
for 1 <= r <= (v-1)/2, since A_x A_y = empty unless y-x and x-y both lie in [r, v-r].
Everything is Fraction/integer arithmetic.
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import comb


def model_moments(v, k, r):
    tot = comb(v, k)
    pA = Fr(comb(v - r, k - 1), tot) if v - r >= k - 1 else Fr(0)
    lam = v * pA
    if v - 2 * r >= k - 2 and v - 2 * r + 1 > 0:
        ppair = Fr(comb(v - 2 * r, k - 2), tot)
    else:
        ppair = Fr(0)
    second = v * pA + v * max(0, v - 2 * r + 1) * ppair
    return lam, second - lam * lam


def brute(v, k, r):
    tot = comb(v, k)
    lam = Fr(0); second = Fr(0)
    for S in combinations(range(v), k):
        Ss = set(S)
        w = 0
        for x in S:
            d = 1
            while (x + d) % v not in Ss:
                d += 1
            if d >= r:
                w += 1
        lam += w; second += w * w
    return lam / tot, second / tot - (lam / tot) ** 2


if __name__ == '__main__':
    for (v, k, r) in [(7, 3, 2), (7, 3, 3), (13, 4, 3), (13, 4, 5), (21, 5, 4), (21, 5, 7), (31, 6, 5)]:
        a = model_moments(v, k, r)
        b = brute(v, k, r)
        print(v, k, r, 'formula', a, 'brute', b, 'MATCH' if a == b else 'MISMATCH')
        assert a == b
    print('all small cases match exactly')
