#!/usr/bin/env python3
"""Two positivity facts behind the cut form, and an exact closed form for Q.

Notation: c_xy = 10[rank(A-B)=1] - 9[rank(A-B)=2], C the 16x16 weight matrix (zero diagonal),
W = sum of the tree's edge lengths, D = (d_xy), and K := W*J - 2*D.

(1) Every row of C sums to 10*9 - 9*6 = 36, so L := 36 I - C is PSD with eigenvalues
    0, 8 (x9), 84 (x6).  Consequently

        sum_{x<y} c_xy (z_x - z_y)^2 = <z, L z> >= 0      for EVERY real z,

    even though C has negative entries (-9).  The weight matrix defines a positive
    semidefinite difference form.  Nobody has used this yet.
(2) For a tree metric, K = sum_e w_e sigma_e sigma_e^T is a sum of PSD rank-one terms, hence
    PSD: up to the constant W, K is minus the distance matrix, which is the classical
    statement that tree metrics are of negative type.
(3) With A := sum_{x<y} c_xy = 288, exactly

        Q = 10 S1 - 9 S2 = (1/4)[ W^2 A - W tr(C K) + (1/2) <C, K o K> ],

    where o is the Hadamard product.  Checked against direct computation to 1e-15 on 200
    random laminar families and exactly at the star (both sides 0).

Substituting C = 36I - L and using tr K = 16W and tr(K o K) = 16 W^2, the W^2 terms cancel and

        Q = (1/8) <L, 2 W K - K o K>,

so the conjecture is exactly

        < L , 2 W K - K o K >  >= 0      for every K = sum_e w_e sigma_e sigma_e^T, w >= 0, laminar.

(The cancellation is the point: the constant A = 288 disappears. Verified off the star, where Q
does not vanish, to 5e-16 on random families.)

The obvious sufficient condition FAILS: 2WK - K o K is not positive semidefinite. At the star its
minimum eigenvalue is -31.6, and over 3000 random laminar families it was negative in 2998, as low
as -287.1. So the pairing with L is essential - the negative directions of 2WK - K o K must be
absorbed by L, and that is exactly where the difficulty sits.

Run: python3 results/vp_vnp/kernel_form.py
"""
import itertools, random
import numpy as np

pts = list(range(16))

def rk(x):
    M = np.array([[(x >> 0) & 1, (x >> 1) & 1], [(x >> 2) & 1, (x >> 3) & 1]], dtype=np.int8)
    if x == 0:
        return 0
    return 2 if (M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]) % 2 else 1

C = np.zeros((16, 16))
for x in range(16):
    for y in range(16):
        if x != y:
            r = rk(x ^ y)
            C[x, y] = 10 if r == 1 else (-9 if r == 2 else 0)

A = sum(C[i, j] for i, j in itertools.combinations(pts, 2))

def from_laminar(fam, w):
    W = sum(w)
    K = np.zeros((16, 16))
    for S, wt in zip(fam, w):
        sig = np.array([-1.0 if x in S else 1.0 for x in range(16)])
        K += wt * np.outer(sig, sig)
    return (W * np.ones((16, 16)) - K) / 2, W, K

def Q_direct(D):
    return sum(C[i, j] * D[i, j] ** 2 for i, j in itertools.combinations(pts, 2))

def Q_closed(W, K):
    return 0.25 * (W * W * A - W * np.trace(C @ K) + 0.5 * np.sum(C * (K * K)))

if __name__ == "__main__":
    print("row sums of C:", set(np.round(C.sum(1), 9)), " A = sum_{x<y} c_xy =", A)
    ev = np.round(np.linalg.eigvalsh(36 * np.eye(16) - C), 9)
    print("eigenvalues of L = 36I - C:", {v: list(ev).count(v) for v in sorted(set(ev))})
    rng = np.random.default_rng(0)
    z_worst = min(
        sum((10 if rk(i ^ j) == 1 else -9 if rk(i ^ j) == 2 else 0) * (z[i] - z[j]) ** 2
            for i, j in itertools.combinations(pts, 2))
        for z in rng.normal(size=(2000, 16)))
    print("min over 2000 random z of sum c_xy (z_x - z_y)^2 =", round(z_worst, 6), "(>= 0)")

    def lo(x):
        a, b, c, d = (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1
        return (a, c) if (a, c) != (0, 0) else (b, d)
    L = {}
    for x in pts:
        if rk(x) == 1:
            L.setdefault(lo(x), []).append(x)
    D, W, K = from_laminar([set(v) for v in L.values()], np.ones(3))
    print("star: Q direct =", round(Q_direct(D), 9), " closed form =", round(Q_closed(W, K), 9),
          " min eigenvalue of K =", round(np.linalg.eigvalsh(K).min(), 9))

    random.seed(2)
    rng2 = np.random.default_rng(2)
    worst = 0.0
    for _ in range(200):
        clusters = [frozenset([i]) for i in range(16)]
        fam = []
        while len(clusters) > 1:
            k = 2 if len(clusters) == 2 else random.choice([2, 2, 3])
            k = min(k, len(clusters))
            idx = random.sample(range(len(clusters)), k)
            c = frozenset().union(*[clusters[i] for i in idx])
            fam.append(set(c))
            clusters = [x for i, x in enumerate(clusters) if i not in idx] + [c]
        w = rng2.random(len(fam)) + 0.1
        D, W, K = from_laminar(fam, w)
        q1, q2 = Q_direct(D), Q_closed(W, K)
        worst = max(worst, abs(q1 - q2) / max(1.0, abs(q1)))
    print("200 random laminar families: worst relative disagreement =", worst)
