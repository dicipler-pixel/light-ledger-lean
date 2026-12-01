# SCRIPT: R3_MOMENTS_RESID
# Is the low closure ratio K3 (and K4) of records just inherited from their low Fano factor F?  A binomial-type count with
# Fano factor F = 1 - p and mean m1 has K3 = 1 - p/(m1 - p) and K4 = 1 - p/(m1 - 2p) (derived from C(n,r) p^r).  The residuals
#   R3 = K3 - (1 - p/(m1 - p)),   R4 = K4 - (1 - p/(m1 - 2p)),   p = 1 - F,
# remove the part of K3, K4 that a pair-level (variance) deficit forces by itself. z-scores against 20 random and 20 gap-shuffles.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1"); sys.path.insert(0, "/home/claude/bb/true_r3")
from r3_moments import readings, matched, gshuffle, sets
from math import comb
def resid(r):
    p = 1 - r["F"]; m1 = r["m1"]
    return r["K3"] - (1 - p / (m1 - p)), r["K4"] - (1 - p / (m1 - 2 * p))
rng = np.random.default_rng(5)
out = {}
for fam, k, A in sets():
    N = A[-1] + 1
    for ul, u in (("N34", int(round(N ** .75))), ("sqrtkN", int(round(math.sqrt(k * N))))):
        if u >= N - 2:
            continue
        own = resid(readings(A, u))
        for nn, mk in (("random", matched), ("gapshuffle", gshuffle)):
            v = np.array([resid(readings(mk(A, rng), u)) for _ in range(20)])
            z = (np.array(own) - v.mean(0)) / v.std(0)
            out.setdefault((fam, ul, nn), []).append(z)
for (fam, ul, nn), zs in sorted(out.items()):
    zs = np.array(zs); n = len(zs)
    def sign(z):
        pos = int((z > 0).sum()); return pos, sum(comb(n, j) for j in range(0, pos + 1)) / 2 ** n
    p3 = sign(zs[:, 0]); p4 = sign(zs[:, 1])
    print("%-8s %-7s vs %-10s n=%3d  R3 z median %+.2f (z>0 in %d, lower-tail sign p %.2g) | R4 z median %+.2f (z>0 in %d, p %.2g)" % (
        fam, ul, nn, n, np.median(zs[:, 0]), p3[0], p3[1], np.median(zs[:, 1]), p4[0], p4[1]))
