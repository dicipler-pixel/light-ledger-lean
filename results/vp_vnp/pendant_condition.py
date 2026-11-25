#!/usr/bin/env python3
"""The pendant-edge condition: OPEN, not dead. An earlier entry in check.md said it failed
"in 2343 of 6000 random tests"; that was wrong, for two reasons, both fixed here.

REDERIVATION. For a tree metric and a matrix A attached at distance l from a point p,

    Q(l) = 10 S1 - 9 S2 = Q0 + 2 T l + 36 l^2,
    T = sum_{C != A} w(A,C) d(p,C),   w = +10 on rank-1 pairs, -9 on rank-2,

with 36 = 10*9 - 9*6 (every matrix has exactly 9 rank-1 and 6 rank-2 partners) and Q0 the value
with A moved onto p. So Q(l) >= 0 for all l >= 0 provided Q0 >= 0 and:

        T >= 0        -> automatic;
        T < 0         -> need Q0 >= T^2/36.

The two errors in the old entry:
  * the random trees were built on random SUBSETS of the 16 matrices, so the object was not a
    metric on the 16 points at all;
  * the criterion was applied without the T < 0 restriction, so cases with T > 0 (which are
    harmless, the quadratic opening upwards) were counted as failures. The star is the clearest
    instance: collapsing a centre matrix onto another centre matrix gives T = +90, so
    36 Q0 - T^2 = -8100 < 0, and that is perfectly consistent with Q(l) = 2*90*l + 36 l^2 > 0.

CORRECTED EVIDENCE: 3000 random trees on all 16 points, integer weights in 1..6, all 16*15
collapses each. Of these 49,402 have T < 0, and in every one of them Q0 >= T^2/36: the minimum of
36 Q0 - T^2 over those cases is +75,719. No failure.

So the one-point induction is a LIVE route, and the statement it needs is:

    for every tree metric on the 16 matrices, every matrix A and every point p of the tree,
        Q(A moved onto p) >= T(A,p)^2 / 36   whenever T(A,p) < 0.

That is a strict strengthening of the conjecture (it implies it by induction on the number of
distinct locations) and nothing here proves it.

Run: python3 results/vp_vnp/pendant_condition.py
"""
import random
import numpy as np

W = np.zeros((16, 16), dtype=np.int64)

def rk(x):
    a, b, c, d = (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1
    if x == 0:
        return 0
    return 2 if (a * d - b * c) % 2 else 1

for x in range(16):
    for y in range(16):
        if x != y:
            W[x, y] = 10 if rk(x ^ y) == 1 else (-9 if rk(x ^ y) == 2 else 0)

def D_of(fam, weights):
    D = np.zeros((16, 16), dtype=np.int64)
    for S, wt in zip(fam, weights):
        mem = np.array([1 if x in S else 0 for x in range(16)], dtype=np.int64)
        D += wt * np.abs(mem[:, None] - mem[None, :])
    return D

def Q(D):
    return int((W * D * D).sum() // 2)

def scan(D):
    """worst 36 Q0 - T^2 over collapses with T < 0; also the harmless minimum overall"""
    best = None
    uncond = None
    nneg = 0
    for A in range(16):
        for B in range(16):
            if B == A:
                continue
            D0 = D.copy()
            D0[A, :] = D[B, :]
            D0[:, A] = D[B, :]
            D0[A, A] = 0
            Q0 = Q(D0)
            T = int(sum(W[A, C] * D[B, C] for C in range(16) if C != A))
            v = 36 * Q0 - T * T
            if uncond is None or v < uncond[0]:
                uncond = (v, A, B, T, Q0)
            if T >= 0:
                continue
            nneg += 1
            if best is None or v < best[0]:
                best = (v, A, B, T, Q0)
    return best, nneg, uncond

if __name__ == "__main__":
    random.seed(5)
    worst = None
    tot = neg = 0
    for _ in range(3000):
        clusters = [frozenset([i]) for i in range(16)]
        fam = []
        while len(clusters) > 1:
            k = 2 if len(clusters) == 2 else random.choice([2, 2, 3, 4])
            k = min(k, len(clusters))
            idx = random.sample(range(len(clusters)), k)
            c = frozenset().union(*[clusters[i] for i in idx])
            fam.append(c)
            clusters = [x for i, x in enumerate(clusters) if i not in idx] + [c]
        weights = [random.randint(1, 6) for _ in fam]
        D = D_of(fam, weights)
        tot += 1
        b, n, u = scan(D)
        neg += n
        if b and (worst is None or b[0] < worst[0]):
            worst = b
    print("trees:", tot, "  collapses with T < 0:", neg)
    print("minimum of 36 Q0 - T^2 over the T < 0 cases:", worst[0],
          " at A =", worst[1], "onto B =", worst[2], " T =", worst[3], " Q0 =", worst[4])
    print("  (>= 0 means the pendant condition held in every case that bites)")

    def lo(x):
        a, b, c, d = (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1
        return (a, c) if (a, c) != (0, 0) else (b, d)
    Lg = {}
    for x in range(16):
        if rk(x) == 1:
            Lg.setdefault(lo(x), []).append(x)
    fam = [frozenset(v) for v in Lg.values()]
    for wts in ([1, 1, 1], [1, 2, 3], [5, 1, 1]):
        D = D_of(fam, wts)
        b, n, u = scan(D)
        print("star", wts, ": T<0 collapses", n, " worst 36Q0-T^2:", b[0] if b else "none",
              "  (unrestricted minimum:", u[0], "at T =", u[3], ")")
