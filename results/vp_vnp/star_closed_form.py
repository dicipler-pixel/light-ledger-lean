#!/usr/bin/env python3
"""An exact closed form for DISJOINT (star) families — the k-legged case, solved analytically.

Setup. c_xy = 10[rank 1] - 9[rank 2] is diagonalised by the characters chi_M(x) = (-1)^<M,x>,
with eigenvalues lambda_M = 36 (M = 0), 28 (rank M = 1), -48 (rank M = 2), so

    c_xy = (1/16) sum_M lambda_M chi_M(x) chi_M(y).

With alpha_S(M) = sum_{x in S} chi_M(x) this gives, for ANY S,T,

    Psi(S,T) := sum_{x in S, y in T} c_xy = (1/16) sum_M lambda_M alpha_S(M) alpha_T(M),

and since Phi(S) = Psi(S, S^c) and alpha_{S^c} = 16 delta_{M,0} - alpha_S,

    Phi(S) = (1/16)[ 36 |S| (16-|S|) - sum_{M != 0} lambda_M alpha_S(M)^2 ].

For a DISJOINT family (a star: blocks S_e with weights w_e, all pairs of blocks disjoint),
Q = sum_e w_e^2 Phi(S_e) + 2 sum_{e<f} w_e w_f Psi(S_e, S_f). Substituting and collecting gives

    Q = sum_e w_e^2 [ (9/2) |S_e| (8 - |S_e|) - (1/8) sum_{M != 0} lambda_M alpha_e(M)^2 ]
        + (1/16) sum_M lambda_M ( sum_e w_e alpha_e(M) )^2 .

Note the baseline (9/2)|S|(8-|S|): positive exactly when every block has at most 8 points.
At the equal-legged three-line star every block has 3 points and Q = 0 exactly, so the negative
contributions from the six rank-2 characters cancel the baseline precisely.

VERIFIED: exactly at the star for three weight vectors (Q = 0, 144, 156), and against direct
computation on 500 random disjoint families with zero mismatches to 1e-9. This is a numerical
verification of an identity derived above, not a proof of the conjecture: for NESTED families the
corresponding character sums do not add, which is exactly where the difficulty lies.

Run: python3 results/vp_vnp/star_closed_form.py
"""
import random
import numpy as np

def rk(x):
    a, b, c, d = (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1
    if x == 0:
        return 0
    return 2 if (a * d - b * c) % 2 else 1

C = np.zeros((16, 16))
for x in range(16):
    for y in range(16):
        if x != y:
            C[x, y] = 10 if rk(x ^ y) == 1 else (-9 if rk(x ^ y) == 2 else 0)

def chi(M, x):
    return (-1) ** (bin(M & x).count("1"))

LAM = {M: (36 if M == 0 else (28 if rk(M) == 1 else -48)) for M in range(16)}

def Q_direct(fam, w):
    D = np.zeros((16, 16))
    for S, wt in zip(fam, w):
        mem = np.array([1.0 if x in S else 0.0 for x in range(16)])
        D += wt * np.abs(mem[:, None] - mem[None, :])
    return float((C * D * D).sum() / 2)

def Q_closed(fam, w):
    k = len(fam)
    al = [[sum(chi(M, x) for x in fam[e]) for M in range(16)] for e in range(k)]
    tot = 0.0
    for e in range(k):
        tot += w[e] ** 2 * ((9 / 2) * len(fam[e]) * (8 - len(fam[e]))
                            - (1 / 8) * sum(LAM[M] * al[e][M] ** 2 for M in range(1, 16)))
    for M in range(16):
        tot += (LAM[M] / 16) * (sum(w[e] * al[e][M] for e in range(k))) ** 2
    return tot

if __name__ == "__main__":
    def lo(x):
        a, b, c, d = (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1
        return (a, c) if (a, c) != (0, 0) else (b, d)
    Lg = {}
    for x in range(16):
        if rk(x) == 1:
            Lg.setdefault(lo(x), []).append(x)
    star = [set(v) for v in Lg.values()]
    print("star blocks:", [sorted(s) for s in star])
    for w in ([1, 1, 1], [1, 2, 3], [0.5, 1, 2.5]):
        print("  w = %-14s Q direct = %12.9f   closed form = %12.9f"
              % (w, Q_direct(star, w), Q_closed(star, w)))
    random.seed(3)
    rng = np.random.default_rng(3)
    bad = 0
    worst = 0.0
    for _ in range(500):
        k = random.randint(2, 5)
        pts = list(range(16))
        random.shuffle(pts)
        fam = []
        i = 0
        for _e in range(k):
            sz = random.randint(1, 5)
            fam.append(set(pts[i:i + sz]))
            i += sz
            if i > 12:
                break
        w = list(rng.random(len(fam)) + 0.2)
        q1, q2 = Q_direct(fam, w), Q_closed(fam, w)
        rel = abs(q1 - q2) / max(1.0, abs(q1))
        if rel > 1e-9:
            bad += 1
            worst = max(worst, rel)
    print("500 random disjoint families: mismatches %d, worst relative difference %.1e" % (bad, worst))
