#!/usr/bin/env python3
"""vp-vnp-links: independent check of the ratio claims in the 'sixteen matrices' note.

The test: S = M_n(F_2); R(x) = [mean over pairs with rank(A-B)=2 of d(x_A,x_B)^2]
                                 / [mean over pairs with rank(A-B)=1 of d(x_A,x_B)^2].

Every number printed here is exact (fractions.Fraction) or comes from a dense
generalised eigenproblem that is exact up to floating point.  Runs in ~10 s.

    python3 results/vp_vnp/vp_check.py
"""
import itertools
from fractions import Fraction as Fr

# ---------- n x n matrices over F_2 as integers ---------------------------------
def rank_of(x, n):
    M = [[(x >> (i * n + j)) & 1 for j in range(n)] for i in range(n)]
    r = 0
    for col in range(n):
        p = next((i for i in range(r, n) if M[i][col]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(n):
            if i != r and M[i][col]:
                M[i] = [a ^ b for a, b in zip(M[i], M[r])]
        r += 1
    return r

def rank_table(n):
    N = 1 << (n * n)
    return N, [rank_of(x, n) for x in range(N)]

def pairs(n):
    """only for n<=3 (n=4 would need C(65536,2) pairs)"""
    N, rk = rank_table(n)
    P = {r: [] for r in range(n + 1)}
    for a, b in itertools.combinations(range(N), 2):
        P[rank_of(a ^ b, n)].append((a, b))
    return N, rk, P

print("=" * 78)
print("1. PAIR COUNTS")
for n in (2, 3, 4):
    N, rk = rank_table(n)
    S = {r: rk.count(r) for r in range(n + 1)}
    print("  n=%d: %d matrices, rank histogram %s" %
          (n, N, S))
    print("       pairs: " + ", ".join("rank %d: %d" % (r, S[r] * N // 2) for r in range(1, n + 1)))

# ---------- flat (Euclidean) maximum: character / Cayley-Laplacian formula -------
print("=" * 78)
print("2. FLAT (EUCLIDEAN) MAXIMUM")
print("   sum over class-r pairs of |x_A-x_B|^2 = x^T L_r x, L_r the Cayley Laplacian")
print("   on (F_2)^{n^2}; both are diagonalised by chi_M(X)=(-1)^{tr(M^T X)}, so")
print("   sup = (C1/Cr) * max_{M!=0} (|S_r|-N_r(M))/(|S_1|-N_1(M)).")
for n in (2, 3, 4):
    N, rk = rank_table(n)
    S = {r: rk.count(r) for r in range(n + 1)}
    C = {r: S[r] * N // 2 for r in range(1, n + 1)}
    best2 = bestn = None
    for m in range(1, n + 1):
        # M = diag(1^m,0,...,0);  tr(M^T X) = sum_{i<m} X_ii
        N_r = {r: 0 for r in range(n + 1)}
        for x in range(N):
            if sum((x >> (i * n + i)) & 1 for i in range(m)) % 2 == 0:
                N_r[rank_of(x, n)] += 1
        r2 = Fr(C[1], C[2]) * Fr(S[2] - N_r[2], S[1] - N_r[1])
        rn = Fr(C[1], C[n]) * Fr(S[n] - N_r[n], S[1] - N_r[1])
        best2 = r2 if best2 is None else max(best2, r2)
        bestn = rn if bestn is None else max(bestn, rn)
    print("   n=%d  rank-2 numerator: %s = %.10f    full-rank numerator: %s = %.10f"
          % (n, best2, float(best2), bestn, float(bestn)))
print("   claimed in the note, as the rank-2 maximum: 2-2^(1-n) = 3/2, 7/4, 15/8")
print("   actual 2-2^(1-n) = the FULL-RANK numerator maximum, exactly, for n=2,3,4.")

# ---------- the three-legged star ------------------------------------------------
def star_ratio(n, legdist2, legname="tree"):
    """centre = every matrix of rank != 1; one leg per nonzero column vector v,
       holding the rank-1 matrices u v^T; leg-to-leg squared distance = legdist2."""
    N, rk, P = pairs(n)
    leg = {}
    for x in range(N):
        if rk[x] != 1:
            continue
        cols = [tuple((x >> (i * n + j)) & 1 for i in range(n)) for j in range(n)]
        v = next(c for c in cols if any(c))
        leg[x] = v
    d2 = lambda a, b: (0 if (a not in leg and b not in leg) else
                       1 if ((a in leg) != (b in leg)) else
                       0 if leg[a] == leg[b] else legdist2)
    s1 = Fr(sum(Fr(d2(a, b)) for a, b in P[1]))
    s2 = Fr(sum(Fr(d2(a, b)) for a, b in P[2]))
    return (s2 / len(P[2])) / (s1 / len(P[1]))

print("=" * 78)
print("3. THE THREE-LEGGED STAR")
print("   n=2, tree metric (leg 1, leg-to-leg 2):  R =", star_ratio(2, 4), "= 5/3")
print("   n=2, Euclidean 120 degrees (leg-to-leg 3): R =", star_ratio(2, 3), "= 3/2")
print("   n=3, same construction with 7 legs (tree): R =", star_ratio(3, 4))

# ---------- hyperbolic ball: 3 legs at 120 degrees --------------------------------
import math
print("=" * 78)
print("4. THE STAR IN THE HYPERBOLIC PLANE (curvature -1), legs at 120 degrees")
print("   cosh d = cosh^2 L + (1/2) sinh^2 L  for two leg ends; as L->inf, d = 2L - ln(4/3)")
N, rk, P = pairs(2)
leg = {}
for x in range(N):
    if rk[x] == 1:
        a, b, c, d = (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1
        leg[x] = (a, c) if (a, c) != (0, 0) else (b, d)
def hyp_ratio(L):
    def d2(a, b):
        if a not in leg and b not in leg:
            return 0.0
        if (a in leg) != (b in leg):
            return L * L
        if leg[a] == leg[b]:
            return 0.0
        return math.acosh(max(math.cosh(L)**2 + 0.5 * math.sinh(L)**2, 1.0))**2
    s1 = sum(d2(a, b) for a, b in P[1]) / len(P[1])
    s2 = sum(d2(a, b) for a, b in P[2]) / len(P[2])
    return s2 / s1
for L in (1, 2, 4, 8, 16, 32, 64):
    print("   L=%3d  R=%.6f" % (L, hyp_ratio(L)))
print("   (the note's 1.536, 1.583, 1.623, 1.645, 1.656, 1.662 = L doubling from 1)")
print("   limit L->inf is 5/3 = %.6f" % (5 / 3))

# ---------- l2 products are a weighted average ------------------------------------
print("=" * 78)
print("5. l2 PRODUCTS OF TWO SPACES: R is a weighted average of the two factors' R")
def star_matrix(kind, L):
    def d(a, b):
        if a not in leg and b not in leg:
            return 0.0
        if (a in leg) != (b in leg):
            return L
        if leg[a] == leg[b]:
            return 0.0
        return 2 * L if kind == "tree" else math.sqrt(3) * L
    return [[d(a, b) for b in range(16)] for a in range(16)]
A, B = star_matrix("tree", 1.0), star_matrix("flat", 1.0)
def ratio(D):
    s1 = sum(D[a][b] ** 2 for a, b in P[1]) / len(P[1])
    s2 = sum(D[a][b] ** 2 for a, b in P[2]) / len(P[2])
    return s2 / s1
D2 = [[math.hypot(A[a][b], B[a][b]) for b in range(16)] for a in range(16)]
w1 = sum(A[a][b] ** 2 for a, b in P[1])
w2 = sum(B[a][b] ** 2 for a, b in P[1])
print("   l2 product of tree star (5/3) and flat star (3/2): R = %.10f" % ratio(D2))
print("   weighted average of 5/3 and 3/2 with weights (%.1f, %.1f) : %.10f"
      % (w1, w2, (w1 * ratio(A) + w2 * ratio(B)) / (w1 + w2)))
print("   => no l2 product of two spaces can beat the better factor.")

# ---------- the note's proposed next step, exactly --------------------------------
print("=" * 78)
print("6. l1 PRODUCT OF TWO TREES (star x segment), the swarm's exact construction")
def dT(a, b):
    if a not in leg and b not in leg:
        return 0
    if (a in leg) != (b in leg):
        return 1
    return 0 if leg[a] == leg[b] else 2
from collections import Counter
tab = {1: Counter(), 2: Counter()}
for a, b in itertools.combinations(range(16), 2):
    r = rank_of(a ^ b, 2)
    if r in tab:
        tab[r][(dT(a, b), ((a >> 3) & 1) ^ ((b >> 3) & 1))] += 1
t = Fr(4, 5)
D1 = sum(c * (Fr(d) + t * dl) ** 2 for (d, dl), c in tab[1].items())
D2s = sum(c * (Fr(d) + t * dl) ** 2 for (d, dl), c in tab[2].items())
R = (D2s / 48) / (D1 / 72)
print("   pair table rank1:", dict(sorted(tab[1].items())))
print("   pair table rank2:", dict(sorted(tab[2].items())))
print("   R(4/5) =", R, "=", float(R), " > 5/3 =", float(Fr(5, 3)))

# ---------- the 5/2 example ------------------------------------------------------
print("=" * 78)
print("7. A NONPOSITIVELY CURVED (l1 / CAT(0) cube) PLACEMENT WITH R = 5/2")
print("   code(A) = (sum of the four entries of A, a11, a22) in F_2^3, Hamming metric.")
print("   These three functionals are independent (kernel = {0, [[0,1],[1,0]]}), so the")
print("   16 matrices map onto 8 vertices of the 3-cube, 8 rank-2 pairs colliding.")
def code(x):
    a, b, c, d = (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1
    return ((a + b + c + d) % 2, a, d)
def dcut(a, b):
    return sum(1 for u, v in zip(code(a), code(b)) if u != v)
h = {1: Counter(), 2: Counter()}
for a, b in itertools.combinations(range(16), 2):
    r = rank_of(a ^ b, 2)
    if r in (1, 2):
        h[r][dcut(a, b)] += 1
print("   rank-1 squared-distance histogram:", dict(sorted(h[1].items())))
print("   rank-2 squared-distance histogram:", dict(sorted(h[2].items())))
s1 = sum(Fr(v * v) * c for v, c in h[1].items()) / len(P[1])
s2 = sum(Fr(v * v) * c for v, c in h[2].items()) / len(P[2])
print("   mean rank-1 squared distance =", s1, "  mean rank-2 =", s2, "  R =", s2 / s1)
print("   (F_2^3 with Hamming distance sits isometrically in (R^3,l1), a product of")
print("    three lines, which is CAT(0).  The three cuts {sum=1}, {a11=1}, {a22=1}")
print("    pairwise cross, so this is neither a tree nor a product of two trees.)")
print("   Adding a fourth coordinate eps*a12 separates the 8 collisions, so injective")
print("   placements approach 5/2 as eps -> 0:  R(eps=0.01) = %.6f" %
      ((lambda e: (lambda D: (sum(Fr(D[a][b]) ** 2 for a, b in P[2]) / 48) /
                   (sum(Fr(D[a][b]) ** 2 for a, b in P[1]) / 72))(
          [[Fr(dcut(a, b)) + e * Fr(((a >> 2) & 1) ^ ((b >> 2) & 1)) if a != b else 0
            for b in range(16)] for a in range(16)]))(Fr(1, 100))))

# ---------- rank metric ----------------------------------------------------------
print("=" * 78)
print("8. THE SCALED RANK METRIC d(A,B)=rank(A-B) -- a genuine metric space")
h1 = Counter(rank_of(a ^ b, 2) for a, b in P[1])
h2 = Counter(rank_of(a ^ b, 2) for a, b in P[2])
m1 = sum(Fr(v * v) * c for v, c in h1.items()) / len(P[1])
m2 = sum(Fr(v * v) * c for v, c in h2.items()) / len(P[2])
print("   rank-1 pairs: all at distance 1 -> mean square", m1)
print("   rank-2 pairs: all at distance 2 -> mean square", m2, " R =", m2 / m1)
print("   so no bound of 2 holds for metric spaces in general; 2 is a bound for prices.")
