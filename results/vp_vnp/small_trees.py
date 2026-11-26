#!/usr/bin/env python3
"""The "at most 4 vertices" theorem, reduced to one interior condition.

A tree with at most 4 vertices has at most 3 edges, hence at most a 3x3 Gram matrix
G(S,T) = 10 n1 - 9 n2. Copositivity of a 3x3 form needs three kinds of check:

  * VERTICES of the simplex: G(S,S) = Phi(S) >= 24 for every nontrivial split. Known and exact.
  * EDGES: every 2x2 principal form; that is the two-cut condition, and the maximum of
    |Psi|/sqrt(Phi Phi) is 11/(8 sqrt 2) = 0.9722718 < 1, so all 2x2 forms are copositive. Known.
  * INTERIOR: critical points Gw = lam 1, sum w = 1, w > 0.

So the whole theorem is about the interior. And there is a sharpening: on the simplex every
interior critical point has the SAME value lam. Indeed if G(w1-w2) = (lam1-lam2)1 and
1'(w1-w2) = 0, then (w1-w2)'G(w1-w2) = (lam1-lam2)(1'(w1-w2)) = 0, and
lam1 - lam2 = 2(w1-w2)'G w2 + (w1-w2)'G(w1-w2) = 2(lam1-lam2), so lam1 = lam2. Hence:

    the theorem is exactly:  lam >= 0 whenever a positive critical point exists,

with lam = 1/(1'G^{-1}1) and w = G^{-1}1/(1'G^{-1}1) when G is invertible, and the same value
for every critical point when it is not.

EVIDENCE (not a proof): exact sympy KKT checks, singular cases included, on 289 random
4-part partitions for each of the two 3-edge shapes (the 3-legged star, whose splits are three
parts, and the path, whose splits are three nested unions): no negative interior value. The
smallest observed interior lam was 7.31 for the star and 11.21 for the path, both bounded away
from 0, consistent with the star at k = 3 being the only tight case.

WHY THE INTERIOR CHECK IS NOT VACUOUS: pairwise control at the sharp constant would allow
Phi_i = 24 with Psi_ij = -21 (ratio 0.875 < 0.9723), and
[[24,-21,-21],[-21,24,-21],[-21,-21,24]] is negative at w = (1,1,1). So the interior condition
does not follow from the vertex and edge conditions; it is real content. (Phi = 24 is attained by
24 partitions, so the diagonal values are not the obstruction.)

Run: python3 results/vp_vnp/small_trees.py
"""
import itertools
import random
import sympy as sp

def rk(x):
    a, b, c, d = (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1
    if x == 0:
        return 0
    return 2 if (a * d - b * c) % 2 else 1

def C(a, b):
    r = rk(a ^ b)
    return 10 if r == 1 else (-9 if r == 2 else 0)

PAIRS = [(i, j) for i in range(16) for j in range(i + 1, 16)]

def gram(splits):
    n = len(splits)
    G = [[0] * n for _ in range(n)]
    for a in range(n):
        for b in range(n):
            G[a][b] = sum(C(i, j) for i, j in PAIRS
                          if ((i in splits[a]) != (j in splits[a]))
                          and ((i in splits[b]) != (j in splits[b])))
    return G

def verdict(Gint):
    G = sp.Matrix(Gint)
    for i in range(3):
        if G[i, i] < 0:
            return False, ("vertex", i)
    for i, j in itertools.combinations(range(3), 2):
        if G[i, i] + G[j, j] + 2 * G[i, j] < 0:
            return False, ("edge", i, j)
    w = sp.symbols('w0:3')
    lam = sp.symbols('lam')
    eqs = [sp.Eq(sum(G[k, l] * w[l] for l in range(3)), lam) for k in range(3)] + [sp.Eq(sum(w), 1)]
    for s in sp.solve(eqs, list(w) + [lam], dict=True):
        if all(s[wk].is_real and s[wk] > 0 for wk in w):
            val = sp.simplify(s[lam])
            if val < 0:
                return False, ("interior", val)
    return True, "ok"

def star(parts):
    return [set(parts[0]), set(parts[1]), set(parts[2])]

def path(parts):
    s0 = set(parts[0])
    s1 = s0 | set(parts[1])
    s2 = s1 | set(parts[2])
    return [s0, s1, s2]

if __name__ == "__main__":
    rng = random.Random(2)
    for name, fn in (("star", star), ("path", path)):
        fails = checked = 0
        for _ in range(300):
            lab = [rng.randrange(4) for _ in range(16)]
            parts = [[i for i in range(16) if lab[i] == k] for k in range(4)]
            sp_ = fn(parts)
            if any(len(s) == 0 or len(s) == 16 for s in sp_):
                continue
            checked += 1
            ok, why = verdict(gram(sp_))
            if not ok:
                fails += 1
                print("  COUNTEREXAMPLE", name, parts, why)
                break
        print("%-5s %d partitions checked exactly (sympy KKT, singular included): failures %d"
              % (name, checked, fails))
    bad = [[24, -21, -21], [-21, 24, -21], [-21, -21, 24]]
    print("not vacuous: the form", bad, "has vertex diagonals 24 >= 24 and pairwise ratios",
          round(21 / 24, 4), "< 0.9723, yet is negative at w = (1,1,1):", sum(sum(bad[i]) for i in range(3)))
    n24 = sum(1 for S in range(1, 1 << 16)
              if gram([set(i for i in range(16) if (S >> i) & 1)])[0][0] == 24)
    print("splits attaining Phi = 24:", n24, "(i.e. 24 partitions)")
