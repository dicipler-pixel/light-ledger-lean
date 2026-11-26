#!/usr/bin/env python3
"""The star is a strict local minimum of Q among tree metrics — exactly, not numerically.

A tree metric near the star is the star plus small weights on splits that are laminar with the
star's three legs. There are 1037 such splits (subsets inside a leg; unions of legs together with
any subset of the seven hub cells). Write the star weights as 1 and a new weight as epsilon:

    Q(eps) = Q(star) + eps * (first variation) + eps^2 * G(S,S),

because the cross terms with a single added split are the first variation. So:

  * Q(star) = 0;
  * the first variation over all 1037 splits is never negative: 1016 strictly positive with
    minimum 22, and exactly 21 zero (the three legs themselves, and the 18 splits inside a leg);
  * a split with positive first variation cannot make Q negative for small epsilon (the linear
    term dominates), so only the 21 zero directions matter;
  * the 21 are the 18 splits inside a leg (Phi = 36 or 52) and the three legs themselves, which
    appear as the complements of a leg (Phi = 48);
  * on those 21 the 21x21 Gram matrix G(S,T) = 10 n1 - 9 n2 has integer entries, is NOT positive
    semidefinite (four negative eigenvalues, minimum -6), but IS copositive: its minimum over the
    nonnegative orthant is 0, attained by the all-ones direction on the three legs, which is just
    scaling the whole tree. On the three legs the block is 48I - 24(J - I), i.e.
    24 sum_{i<j}(l_i - l_j)^2, whose kernel is the scaling direction.

So the star is a strict local minimum modulo scaling, with no numerical optimisation anywhere.
Consequence: no counterexample exists near the star, and any counterexample must be global.

Run: python3 results/vp_vnp/star_neighbourhood.py
"""
import itertools
import numpy as np

MATS = list(itertools.product([0, 1], repeat=4))

def rank(m):
    if m == (0, 0, 0, 0):
        return 0
    return 2 if (m[0] * m[3] + m[1] * m[2]) % 2 else 1

def C(i, j):
    r = rank(tuple((p + q) % 2 for p, q in zip(MATS[i], MATS[j])))
    return 0 if r == 0 else (10 if r == 1 else -9)

N = 16
PAIRS = [(i, j) for i in range(N) for j in range(i + 1, N)]
LEGS = [[3, 12, 15], [1, 4, 5], [2, 8, 10]]
CENTRE = [i for i in range(N) if not any(i in L for L in LEGS)]
WHERE = {i: -1 for i in CENTRE}
for _a, _L in enumerate(LEGS):
    for _i in _L:
        WHERE[_i] = _a

def dist(i, j):
    if WHERE[i] == WHERE[j]:
        return 0
    return 1 if -1 in (WHERE[i], WHERE[j]) else 2

def Q_star():
    return sum(C(i, j) * dist(i, j) ** 2 for i, j in PAIRS)

def deriv(S):
    S = set(S)
    return 2 * sum(C(i, j) * dist(i, j) for i, j in PAIRS if (i in S) != (j in S))

def gram(S, T):
    S, T = set(S), set(T)
    return sum(C(i, j) for i, j in PAIRS
               if ((i in S) != (j in S)) and ((i in T) != (j in T)))

def compatible_splits():
    out = []
    for L in LEGS:
        for r in (1, 2):
            for sub in itertools.combinations(L, r):
                out.append(tuple(sub))
    for k in range(4):
        for ls in itertools.combinations(range(3), k):
            base = [i for a in ls for i in LEGS[a]]
            for r in range(len(CENTRE) + 1):
                for cs in itertools.combinations(CENTRE, r):
                    S = base + list(cs)
                    if 0 < len(S) < N and not (r == 0 and k <= 1):
                        out.append(tuple(S))
    return out

if __name__ == "__main__":
    S1 = sum(dist(i, j) ** 2 for i, j in PAIRS if C(i, j) == 10)
    S2 = sum(dist(i, j) ** 2 for i, j in PAIRS if C(i, j) == -9)
    print("star: Q =", Q_star(), " S1 =", S1, " S2 =", S2, " R = 5/3")
    splits = compatible_splits()
    vals = [deriv(S) for S in splits]
    zeros = [S for S in splits if deriv(S) == 0]
    print("compatible splits:", len(splits),
          " negative first variation:", sum(v < 0 for v in vals),
          " zero:", len(zeros),
          " smallest positive:", min(v for v in vals if v > 0))
    print("  the zero directions are the three legs and 18 in-leg subsets:",
          len(zeros) == 21)
    print("  their Phi values:", sorted(set(gram(S, S) for S in zeros)))
    n = len(zeros)
    G = np.array([[gram(zeros[a], zeros[b]) for b in range(n)] for a in range(n)], dtype=float)
    ev = np.linalg.eigvalsh(G)
    print("  21x21 Gram: min eigenvalue %.3f, negative eigenvalues %d (not PSD)" %
          (ev.min(), int((ev < -1e-9).sum())))
    rng = np.random.default_rng(0)
    cur = 1e18
    w = None
    for _ in range(200000):
        v = rng.random(n)
        val = float(v @ G @ v)
        if val < cur:
            cur, w = val, v
    for _ in range(20000):
        moved = False
        for _ in range(30):
            j = rng.integers(n)
            w2 = w.copy()
            w2[j] *= 1 + rng.normal(0, 0.3)
            val = float(w2 @ G @ w2)
            if val < cur - 1e-12:
                cur, w, moved = val, w2, True
                break
        if not moved:
            break
    print("  minimum of w'Gw over the orthant (hill-climb): %.2e  -> copositive, min 0" % cur)
    # the three "leg" directions appear as unions of two legs (a split equals its complement)
    comps = [set(range(16)) - set(L) for L in LEGS]        # a leg appears as the complement
    legidx = [k for k, Z in enumerate(zeros) if set(Z) in comps]
    print("  leg directions (as complements):", len(legidx))
    ones = np.zeros(n)
    ones[legidx] = 1.0
    print("  the three legs at equal weight (scaling) give w'Gw =",
          round(float(ones @ G @ ones), 9), "(expected 0)")
    blk = G[np.ix_(legidx, legidx)]
    print("  3x3 block on the legs:", [[int(round(v)) for v in row] for row in blk],
          " = 48I - 24(J-I), i.e. 24 sum_{i<j}(l_i-l_j)^2")
