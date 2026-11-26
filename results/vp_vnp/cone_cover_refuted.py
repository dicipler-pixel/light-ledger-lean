#!/usr/bin/env python3
"""The signing-cone cover is FALSE, and therefore folding cannot prove any frustrated star.

The proposal it refutes. At a fixed weight vector the folding correction is a number,
C_sigma(w) = 4 sum_{active(sigma)} G(S_e,S_f) w_e w_f, and Q = <p,Lp> + C_sigma(w) with the first
term nonnegative. So Q >= 0 at that w would follow if SOME signing had C_sigma(w) >= 0. The hope
was that the cones {w : C_sigma(w) >= 0} cover the orthant.

THE COUNTEREXAMPLE. In K_{1,5} put three singleton legs at 0, I and A = [[1,1],[1,0]]. Every
pairwise difference has rank 2 - rk(I) = rk(A) = rk(A+I) = 2 - so all three G entries are -9 and
all three splits are disjoint, so a pair is active exactly when the two signs agree. Hence

    C_sigma = 4 * (number of same-sign pairs among three) * (-9) * w_i w_j,
    giving -108 when all signs agree and -36 when exactly two do. Both negative:

        no signing covers w = (1,1,1,0,0).

The strictly positive version also fails: with w = (1,1,1,eps,eps) for eps = 1/1000, and over ALL
8192 ways of distributing the remaining 13 matrices between legs 4, 5 and the centre, the largest
correction over the 32 signings is -35.32, still negative.

WHAT THIS DOES AND DOES NOT SETTLE. It refutes the cone-cover route, not the tree bound: the
degenerate instance still has actual Q = 54 > 0, so the fold simply fails to prove it. And the
construction is not special to K_{1,5} - three mutually rank-2 singletons exist in any star with at
least three legs - so folding is provably incapable of proving any frustrated star, in agreement
with the earlier zero-diagonal observation. The three open six-vertex shapes therefore need full
enumeration with exact KKT (as the double star and arms (1,1,3) were closed) or a different argument.

Contributed by a swarm member and verified independently here.
"""
import itertools

def rk(x):
    a, b, c, d = (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1
    if x == 0:
        return 0
    return 2 if (a * d - b * c) % 2 else 1

C = [[0] * 16 for _ in range(16)]
for x in range(16):
    for y in range(16):
        if x != y:
            C[x][y] = 10 if rk(x ^ y) == 1 else -9

SIGNS = list(itertools.product([1, -1], repeat=5))

def correction(g, w, s):
    return 4 * sum(g[a][b] * w[a] * w[b]
                   for a in range(5) for b in range(a + 1, 5) if s[a] == s[b])

if __name__ == "__main__":
    legs = [0, 9, 14]          # zero matrix, I, A = [[1,1],[1,0]]
    print("ranks among the three singletons:",
          [rk(legs[i] ^ legs[j]) for i in range(3) for j in range(i + 1, 3)])
    g = [[0.0] * 5 for _ in range(5)]
    for a in range(3):
        for b in range(3):
            if a != b:
                g[a][b] = C[legs[a]][legs[b]]
    print("their pair weights:", [g[a][b] for a in range(3) for b in range(a + 1, 3)])
    w = [1.0, 1.0, 1.0, 0.0, 0.0]
    vals = sorted({correction(g, w, s) for s in SIGNS})
    print("corrections over the 32 signings at w = (1,1,1,0,0):", vals, " max =", max(vals))
    print("=> no signing covers this instance; the folding route is dead for frustrated stars.")
    rest = [x for x in range(16) if x not in legs]
    best = -1e18
    for split in range(1 << len(rest)):
        blocks = [set([legs[0]]), set([legs[1]]), set([legs[2]]),
                  set(rest[i] for i in range(len(rest)) if (split >> i) & 1),
                  set(rest[i] for i in range(len(rest)) if not (split >> i) & 1)]
        gg = [[sum(C[x][y] for x in blocks[a] for y in blocks[b]) for b in range(5)] for a in range(5)]
        ww = [1.0, 1.0, 1.0, 1e-3, 1e-3]
        best = max(best, max(correction(gg, ww, s) for s in SIGNS))
    print("strictly positive w = (1,1,1,1e-3,1e-3), best over all 8192 splits: %.3f" % best)
    # the docstring's other number: the actual Q of the degenerate instance, with the 13
    # remaining matrices at the centre and lengths (1,1,1,0,0).
    centre = set(rest)
    pos = {x: 0 for x in centre}
    for i, L in enumerate(legs):
        pos[L] = i + 1
    w = [1.0, 1.0, 1.0, 0.0, 0.0]
    d = {}
    for a in range(16):
        for b in range(16):
            p, q = pos[a], pos[b]
            if p == q:
                d[a, b] = 0.0
            elif p == 0:
                d[a, b] = w[q - 1]
            elif q == 0:
                d[a, b] = w[p - 1]
            else:
                d[a, b] = w[p - 1] + w[q - 1]
    S1 = sum(d[a, b] ** 2 for a in range(16) for b in range(a + 1, 16) if rk(a ^ b) == 1)
    S2 = sum(d[a, b] ** 2 for a in range(16) for b in range(a + 1, 16) if rk(a ^ b) == 2)
    print("degenerate instance: S1 = %g, S2 = %g, actual Q = 10*S1 - 9*S2 = %g"
          % (S1, S2, 10 * S1 - 9 * S2))
