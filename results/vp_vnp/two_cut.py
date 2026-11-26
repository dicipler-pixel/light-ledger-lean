#!/usr/bin/env python3
"""Two-cut copositivity: the k = 2 case of the tree bound, and it holds with room to spare.

For a laminar pair of splits there are two shapes, and both reduce to the same scalar
condition. Put Phi(X) = Psi(X, X^c) (the diagonal term of the split X) and
Psi(A,B) = sum_{x in A, y in B} c_xy.
  * disjoint splits S, T:   the form is  w_S^2 Phi(S) + 2 w_S w_T Psi(S,T) + w_T^2 Phi(T);
  * nested T subset S:      the cross term is Psi(T, S^c), and Phi(S) = Psi(S, S^c), so with
                            A = T and B = S^c the form is again
                            w_A^2 Phi(A) + 2 w_A w_B Psi(A,B) + w_B^2 Phi(B).
So in both cases copositivity is equivalent to the single scalar inequality

        |Psi(A,B)| <= sqrt(Phi(A) Phi(B))     for all disjoint A, B.

RESULT. The largest ratio found is  sqrt(121/128) = 11/(8 sqrt 2) = 0.9722718..., at

    A = {0,3,4,6,8,9,13,14,15}, B = {1,2,5,7,10,11}:  Psi = 198, Phi(A) = 288, Phi(B) = 144,
    ratio^2 = 198^2/(288*144) = 121/128.

So the two-cut form is copositive with margin, ratio < 1. Equality would need |Psi| =
sqrt(Phi(A)Phi(B)); that happens only when A u B is everything, i.e. when the two splits are
the same partition (a degenerate case), which is why equality is never attained by two
distinct edges.

An earlier version of this file reported 0.9455 = 52/55, found by hill-climbing from random
starts. That was a hill-climb artefact: seeding from the grid's rows, columns and unions of
legs reaches 11/(8 sqrt 2) at once. The maximum over all disjoint pairs is exactly 11/(8 sqrt 2)
and is now verified exhaustively in `two_cut_exhaustive.py`, which searches all 3^16 assignments
(43,046,721) using 2 Psi = Phi(A) + Phi(B) - Phi(A u B) and finds no larger ratio.  This file
itself still only exhibits the lower bound.

So no two-edge tree is a counterexample to the tree bound, by a margin.

Run: python3 results/vp_vnp/two_cut.py
"""
import random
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

ONES = np.ones(16, dtype=np.int64)
MEM = {X: np.array([(X >> x) & 1 for x in range(16)], dtype=np.int64) for X in range(1 << 16)}
PHI = {}
for X in range(1, 1 << 16):
    m = MEM[X]
    if m.sum() != 16:
        PHI[X] = int(m @ C @ (ONES - m))

FULL = (1 << 16) - 1

def psi(A, B):
    return int(MEM[A] @ C @ MEM[B])

def ratio(A, B):
    """None unless A, B are disjoint, nonempty and give two DISTINCT splits."""
    if A == 0 or B == 0 or (A & B) != 0 or (A | B) == FULL:
        return None
    return abs(psi(A, B)) / np.sqrt(PHI[A] * PHI[B])

if __name__ == "__main__":
    print("splits:", len(PHI), "  min Phi:", min(PHI.values()))
    print("degenerate case (two splits coincide, A = B^c): Phi =", PHI[0b00001111], " " if False else "")
    A0 = (1 << 0) | (1 << 3) | (1 << 7) | (1 << 9) | (1 << 10) | (1 << 13)
    B0 = (1 << 2) | (1 << 5) | (1 << 6) | (1 << 8) | (1 << 12) | (1 << 15)
    Ar = (1 << 0) | (1 << 3) | (1 << 4) | (1 << 6) | (1 << 8) | (1 << 9) | (1 << 13) | (1 << 14) | (1 << 15)
    Br = (1 << 1) | (1 << 2) | (1 << 5) | (1 << 7) | (1 << 10) | (1 << 11)
    print("true max (lower bound): Psi =", psi(Ar, Br), " Phi =", PHI[Ar], PHI[Br],
          " ratio =", round(ratio(Ar, Br), 9), " = sqrt(121/128)")
    print("old hill-climb value: Psi =", psi(A0, B0), " Phi =", PHI[A0], PHI[B0], " ratio =", round(ratio(A0, B0), 6))
    random.seed(7)
    best = (ratio(Ar, Br), (Ar, Br))          # seeded with the known optimum
    starts = [(Ar, Br), (A0, B0)]
    for _ in range(60):
        a = random.getrandbits(16)
        b = random.getrandbits(16) & ~a
        if a and b and (a | b) != FULL:
            starts.append((a, b))
    for A0s, B0s in starts:
        A, B = A0s, B0s
        cur = ratio(A, B)
        if cur is None:
            continue
        for _ in range(6000):
            moved = False
            for _ in range(40):
                bit = 1 << random.randrange(16)
                A2, B2 = (A ^ bit, B) if random.random() < 0.5 else (A, B ^ bit)
                r2 = ratio(A2, B2)
                if r2 is not None and r2 > cur + 1e-15:
                    A, B, cur = A2, B2, r2
                    moved = True
                    break
            if not moved:
                break
        if cur > best[0]:
            best = (cur, (A, B))
    # structured seeds: grid rows, columns and unions of legs
    U = [0, 6, 11, 13]; V = [0, 7, 9, 14]
    cell = {u ^ v: (i, j) for i, u in enumerate(U) for j, v in enumerate(V)}
    inv = {v: k for k, v in cell.items()}
    seeds = []
    for i in range(4):
        seeds.append(sum(1 << inv[(i, j)] for j in range(4)))
    for j in range(4):
        seeds.append(sum(1 << inv[(i, j)] for i in range(4)))
    for rows in ((0, 3), (1, 2), (0, 2), (1, 3)):
        for cols in ((0, 1), (2, 3), (0, 2), (1, 3)):
            seeds.append(sum(1 << inv[(i, j)] for i in rows for j in cols))
    for s1 in seeds:
        for s2 in seeds:
            if s1 and s2 and (s1 & s2) == 0 and (s1 | s2) != FULL:
                A, B = s1, s2
                cur = ratio(A, B)
                if cur is None:
                    continue
                for _ in range(4000):
                    moved = False
                    for _ in range(80):
                        bit = 1 << random.randrange(16)
                        A2, B2 = (A ^ bit, B) if random.random() < 0.5 else (A, B ^ bit)
                        r2 = ratio(A2, B2)
                        if r2 is not None and r2 > cur + 1e-15:
                            A, B, cur = A2, B2, r2
                            moved = True
                            break
                    if not moved:
                        break
                if cur > best[0]:
                    best = (cur, (A, B))
    A, B = best[1]
    print("best DISTINCT-split ratio found:", round(best[0], 9), "(copositive iff <= 1)")
    print("   A =", [x for x in range(16) if (A >> x) & 1])
    print("   B =", [x for x in range(16) if (B >> x) & 1])
    print("   Psi =", psi(A, B), " Phi(A) =", PHI[A], " Phi(B) =", PHI[B],
          " slack =", round(psi(A, B) + np.sqrt(PHI[A] * PHI[B]), 6))
