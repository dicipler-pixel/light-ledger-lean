#!/usr/bin/env python3
"""The 36-rectangle decomposition of the sixteen-matrix test, and why a four-point
inequality cannot prove the tree bound.

In the grid, a rank-1 pair is the diagonal of exactly one of the 36 sub-rectangles, and a
rank-2 pair is a side of exactly three. Hence, writing Side/Dia for the sums of squared
distances over the four sides / two diagonals of a rectangle,

    sum over rectangles of Side = 3*S2,      sum over rectangles of Dia = S1,

so the tree bound  S2 <= (10/9) S1  is equivalent to

    sum over rectangles of (Side - 3*Dia) <= S1/3.

A per-rectangle bound Side <= lambda*Dia would give it for lambda = 10/3, but no such bound
holds, even with a positive diagonal. At the 5/3 star the rectangle ratios take the values
2, 3 and 4, so lambda must be at least 4 there; and over all four-point tree metrics
Side/Dia is UNBOUNDED: take a quartet with points 0,1 coincident (pendants 0), and pendants
1,1 on the other side with a long internal edge m -- then Dia = 4 while Side = 4(m+1)^2, so
the ratio is (m+1)^2. So a rectangle never carries the inequality on its own.

What survives is a global statement, equivalent to the conjecture:

    sum over the 36 rectangles of (Side - 3*Dia) <= S1/3.

At the star this is an equality: the left side is 27 and S1/3 = 27. So a proof of the tree
bound is exactly a proof that the rectangles cannot all be bad at once -- the four-point
level is where the difficulty lives, not where it is resolved.

Run: python3 results/vp_vnp/rectangles.py
"""
import itertools
from fractions import Fraction as Fr
import numpy as np

pts = list(range(16))

def rk(x):
    M = np.array([[(x >> 0) & 1, (x >> 1) & 1], [(x >> 2) & 1, (x >> 3) & 1]], dtype=np.int8)
    if x == 0:
        return 0
    return 2 if (M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]) % 2 else 1

U = [0, 6, 11, 13]
V = [0, 7, 9, 14]
cell = {u ^ v: (i, j) for i, u in enumerate(U) for j, v in enumerate(V)}

def bits(x):
    return ((x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1)

leg = {}
for x in pts:
    if rk(x) != 1:
        continue
    a, b, c, d = bits(x)
    leg[x] = (a, c) if (a, c) != (0, 0) else (b, d)

def d2star(a, b):
    if a not in leg and b not in leg:
        return 0
    if (a in leg) != (b in leg):
        return 1
    return 0 if leg[a] == leg[b] else 4

def rect_stats(dist2):
    out = []
    for rows in itertools.combinations(range(4), 2):
        for cols in itertools.combinations(range(4), 2):
            c = [[k for k, p in cell.items() if p == (r, cc)][0] for r in rows for cc in cols]
            sides = [(c[0], c[1]), (c[0], c[2]), (c[1], c[3]), (c[2], c[3])]
            diags = [(c[0], c[3]), (c[1], c[2])]
            S = sum(Fr(dist2(*p)) for p in sides)
            D = sum(Fr(dist2(*p)) for p in diags)
            out.append((S, D))
    return out

if __name__ == "__main__":
    S1 = sum(Fr(d2star(a, b)) for a, b in itertools.combinations(pts, 2) if rk(a ^ b) == 1)
    S2 = sum(Fr(d2star(a, b)) for a, b in itertools.combinations(pts, 2) if rk(a ^ b) == 2)
    st = rect_stats(d2star)
    print("star: S1, S2 =", S1, S2)
    print("  sum of Side over 36 rectangles =", sum(s for s, _ in st), " 3*S2 =", 3 * S2)
    print("  sum of Dia  over 36 rectangles =", sum(d for _, d in st), "  S1 =", S1)
    print("  rectangle ratios Side/Dia:", sorted({s / d for s, d in st if d > 0}, key=float))
    print("  sum of (Side - 3*Dia) =", sum(s - 3 * d for s, d in st), "  S1/3 =", Fr(S1, 3))

    # four-point maxima: both tree shapes, all three pairings
    def star_d(par):
        a, b, c, d = par
        return {(0, 1): a+b, (0, 2): a+c, (0, 3): a+d, (1, 2): b+c, (1, 3): b+d, (2, 3): c+d}
    def quart_d(par):
        p, q, r, s, m = par
        return {(0, 1): p+q, (2, 3): r+s, (0, 2): p+m+r, (0, 3): p+m+s, (1, 2): q+m+r, (1, 3): q+m+s}
    pairings = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    rng = np.random.default_rng(0)
    print("\nnondegenerate four-point maxima of Side/Dia (dense random search):")
    for name, gen, dim in (("star", star_d, 4), ("quartet", quart_d, 5)):
        for k, pr in enumerate(pairings):
            best = 0.0
            for _ in range(20000):
                D = gen(rng.random(dim) * 3)
                dg = sum(D[t] ** 2 for t in pr)
                if dg < 1e-9:
                    continue
                best = max(best, sum(D[t] ** 2 for t in D if t not in pr) / dg)
            print("   %-8s pairing %d -> %.6f" % (name, k, best))
