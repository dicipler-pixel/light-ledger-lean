#!/usr/bin/env python3
"""The worst laminar cross term, exactly.

Write c_xy = 10[rank(A-B)=1] - 9[rank(A-B)=2] and, for two splits S,T,
G(S,T) = 10 n1 - 9 n2 with n_k the number of rank-k pairs separated by both.

For a laminar pair the only two shapes are:
  * disjoint S,T:   G(S,T) = Psi(S,T) where Psi(A,B) = sum_{x in A, y in B} c_xy;
  * nested T subset S:  the pairs separated by both are exactly those with one point in T
    and the other in S^c, so G(S,T) = Psi(T, S^c) with T disjoint from S^c.
So the worst laminar cross term is min over DISJOINT (A,B) of Psi(A,B), and for fixed A the
minimum over B is the sum of the negative entries of C 1_A outside A. That is 65536 exact
steps -- no search.

RESULT: the minimum is exactly -68, attained by A = {0,2,4,6}, B = {9,11,13,15}
(n1 = 4, n2 = 12, so 10*4 - 9*12 = -68). Because the cross terms are genuinely negative,
10 S1 - 9 S2 is NOT a sum of nonnegative per-edge pieces: no termwise certificate exists.

Run: python3 results/vp_vnp/cross_term.py
"""
import itertools
import numpy as np

pts = list(range(16))

def rk(x):
    M = np.array([[(x >> 0) & 1, (x >> 1) & 1], [(x >> 2) & 1, (x >> 3) & 1]], dtype=np.int8)
    if x == 0:
        return 0
    return 2 if (M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]) % 2 else 1

C = np.zeros((16, 16), dtype=np.int64)
for x in range(16):
    for y in range(16):
        if x != y:
            r = rk(x ^ y)
            C[x, y] = 10 if r == 1 else (-9 if r == 2 else 0)

def psi(A, B):
    return int(sum(C[x, y] for x in A for y in B))

if __name__ == "__main__":
    print("A = {0,2,4,6}, B = {9,11,13,15}, disjoint: Psi =", psi({0, 2, 4, 6}, {9, 11, 13, 15}))
    P = np.array(list(itertools.combinations(pts, 2)))
    cls = np.array([rk(i ^ j) for i, j in P])
    m1, m2 = cls == 1, cls == 2

    def crossmask(S):
        ins = np.zeros(16, bool)
        ins[list(S)] = True
        return ins[P[:, 0]] ^ ins[P[:, 1]]

    S, T = set(pts) - {0, 2, 4, 6}, {9, 11, 13, 15}
    both = crossmask(S) & crossmask(T)
    n1, n2 = int((both & m1).sum()), int((both & m2).sum())
    print("as a nested pair T subset S: n1 =", n1, " n2 =", n2, " G = 10n1 - 9n2 =", 10 * n1 - 9 * n2)

    best = 0
    arg = None
    for Am in range(1 << 16):
        memA = np.array([(Am >> x) & 1 for x in range(16)], dtype=np.int64)
        if memA.sum() in (0, 16):
            continue
        v = C @ memA
        contrib = int(np.where((memA == 0) & (v < 0), v, 0).sum())
        if contrib < best:
            best, arg = contrib, Am
    A = [x for x in range(16) if (arg >> x) & 1]
    Bm = 0
    memA = np.array([(arg >> x) & 1 for x in range(16)], dtype=np.int64)
    v = C @ memA
    for y in range(16):
        if memA[y] == 0 and v[y] < 0:
            Bm |= 1 << y
    B = [x for x in range(16) if (Bm >> x) & 1]
    print("exhaustive minimum over disjoint pairs: Psi =", best, " at A =", A, ", B =", B)
