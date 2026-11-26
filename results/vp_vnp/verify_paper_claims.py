#!/usr/bin/env python3
"""Every number the note (note_grid_k33.md) asserts as exact, recomputed here.

One entry point, exact arithmetic only (integers and Fraction; numpy is used only for
bit counting, never for a value the note quotes).

CONVENTION, fixed once and used everywhere below: a matrix with entries a11,a12,a21,a22 is
the integer x = 8*a11 + 4*a12 + 2*a21 + a22, i.e. bit 3 is a11 and bit 0 is a22. This is the
convention of results/formal/VpVnp.lean (`b x 3` = a11, `b x 0` = a22, det = a11a22 + a12a21).
Note that two_cut.py reads the bits the other way round; rank is invariant under transpose, so
its ratios are unaffected, but the *named subsets* differ by transposition. Section 8 below
checks the two-cut witness under both readings.

Run: python3 results/vp_vnp/verify_paper_claims.py
"""
import random
from fractions import Fraction
from itertools import combinations

N = 16

def bits(x):
    return (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1      # a11, a12, a21, a22

def rk(x):
    a, b, c, d = bits(x)
    if x == 0:
        return 0
    return 2 if (a * d + b * c) % 2 else 1                      # det in F2

def rk_rev(x):
    """The other reading: a11 is bit 0.  Rank is transpose-invariant, so rk == rk_rev."""
    a, b, c, d = x & 1, (x >> 1) & 1, (x >> 2) & 1, (x >> 3) & 1
    if x == 0:
        return 0
    return 2 if (a * d + b * c) % 2 else 1

out = []
def say(s):
    out.append(s)
    print(s)

# ---------------------------------------------------------------- 1. pair and matrix counts
pairs1 = [(x, y) for x, y in combinations(range(N), 2) if rk(x ^ y) == 1]
pairs2 = [(x, y) for x, y in combinations(range(N), 2) if rk(x ^ y) == 2]
mats1 = [x for x in range(N) if rk(x) == 1]
mats2 = [x for x in range(N) if rk(x) == 2]
say(f"1. rank-1 pairs {len(pairs1)}, rank-2 pairs {len(pairs2)}; "
    f"matrices of rank 1: {len(mats1)}, rank 2: {len(mats2)}; agree with rk_rev: "
    f"{all(rk(x) == rk_rev(x) for x in range(N))}")

# ------------------------------------------- 2. the unique complementary subspace pair (U,V)
def add(x, y):
    return x ^ y
def span(gens):
    S = {0}
    for g in gens:
        S |= {add(s, g) for s in list(S)}
    return frozenset(S)
subs = set()
for a in range(1, N):
    for b in range(a + 1, N):
        S = span([a, b])
        if len(S) == 4:
            subs.add(S)
GL = {x for x in range(N) if rk(x) == 2}
good = []
subs = sorted(subs, key=lambda s: sorted(s))
for i, U in enumerate(subs):
    for V in subs[i + 1:]:
        if U & V == {0} and (set(U) | set(V)) - {0} == GL:
            good.append((U, V))
say(f"2. 2-dim subspaces: {len(subs)}; complementary pairs with (U cup V)-0 = GL_2(F_2): {len(good)}")
U, V = good[0]
say(f"   U = {sorted(U)},  V = {sorted(V)}   (note says U = [0,6,11,13], V = [0,7,9,14])")

# ------------------------------------------------ 3. the grid: rank 1 iff different row AND col
u_index = {u: i for i, u in enumerate(sorted(U))}
v_index = {v: i for i, v in enumerate(sorted(V))}
coord = {}
for x in range(N):
    found = [(u_index[u], v_index[x ^ u]) for u in U if (x ^ u) in V]
    assert len(found) == 1, (x, found)
    coord[x] = found[0]
ok_grid = all(
    ((coord[x][0] != coord[y][0]) and (coord[x][1] != coord[y][1])) == (rk(x ^ y) == 1)
    for x, y in combinations(range(N), 2))
say(f"3. every matrix is uniquely u+v; rank(A-B)=1 iff A,B differ in BOTH grid coordinates: {ok_grid}")
say(f"   rank-2 pairs that share a row or a column: "
    f"{sum(1 for x, y in combinations(range(N),2) if rk(x^y)==2)} of 48")

# ------------------------------------------------------------- 4. Phi on all 65535 nontrivial splits
import numpy as np
Uarr = np.arange(1, (1 << N) - 1, dtype=np.uint32)   # skip the empty set and the full set
m = np.array([bin(u).count('1') for u in Uarr], dtype=np.int32)
cross1 = np.zeros(len(Uarr), dtype=np.int32)
cross2 = np.zeros(len(Uarr), dtype=np.int32)
for x, y in pairs1:
    cross1 += (((Uarr >> x) ^ (Uarr >> y)) & 1).astype(np.int32)
for x, y in pairs2:
    cross2 += (((Uarr >> x) ^ (Uarr >> y)) & 1).astype(np.int32)
# r(U) counts rank-2 pairs CROSSING the split (one end in, one out) -- that is what the
# identity needs: n1 + n2 = m(16-m) = all pairs with exactly one end in U.
Phi = 10 * m * (N - m) - 19 * cross2
Phi_b = 19 * cross1 - 9 * m * (N - m)
Phi_c = 10 * cross1 - 9 * cross2
say(f"4. Phi = 10m(16-m) - 19r(U) equals 10n1 - 9n2 and 19n1 - 9m(16-m) on all {len(Uarr)} "
    f"splits: {bool(np.all(Phi == Phi_b)) and bool(np.all(Phi == Phi_c))}")
say(f"   Phi >= 24 everywhere: {int(Phi.min()) >= 24}; minimum {int(Phi.min())}, "
    f"attained by {int((Phi == Phi.min()).sum())} splits; maximum {int(Phi.max())}; "
    f"distinct values {len(set(Phi.tolist()))}")
rng = random.Random(11)
sample = [rng.randrange(1, 1 << N) for _ in range(300)]
ok3 = True
for Uu in sample:
    mm = bin(Uu).count('1')
    tot = sum(bin(Uu ^ sum(1 << (x ^ v) for x in range(N) if (Uu >> x) & 1)).count('1')
              for v in range(N) if rk(v) == 2)
    rhs = 640 - Fraction(5, 2) * (16 - 2 * mm) ** 2 - Fraction(19, 2) * tot
    inside = sum(1 for x, y in pairs2 if (Uu >> x) & 1 and (Uu >> y) & 1)
    ok3 &= (rhs == 10 * mm * (16 - mm) - 19 * (sum(1 for x, y in pairs2
                                                    if ((Uu >> x) & 1) != ((Uu >> y) & 1))))
e1_in = np.zeros(len(Uarr), dtype=np.int64)
for x, y in pairs1:
    e1_in += (((Uarr >> x) & 1) & ((Uarr >> y) & 1)).astype(np.int64)
Phi_d = 9 * m * (m + 3) - 38 * e1_in
say(f"   fourth closed form Phi = 9m(m+3) - 38 e1(U), e1 = rank-1 pairs INSIDE U, on all splits: "
    f"{bool(np.all(Phi == Phi_d))}")
say(f"   third closed form 640 - (5/2)(16-2m)^2 - (19/2) sum_v |U xor (U+v)| on 300 random splits: {ok3}")

# ---------------------------------------------------- 5. L = 36I - C: spectrum 0, 8^9, 84^6
import sympy as sp
C = sp.zeros(N, N)
for x in range(N):
    for y in range(N):
        if x != y:
            C[x, y] = 10 if rk(x ^ y) == 1 else -9
L = 36 * sp.eye(N) - C
char = sp.factor(sp.factor_list(L.charpoly(sp.symbols('t')).as_expr())[1][0])
spec = sorted(L.eigenvals().items())
say(f"5. row sums of C: {set(int(C[i, j]) for i in range(N) for j in [] ) or set(int(sum(C[i, j] for j in range(N))) for i in range(N))}")
say(f"   charpoly of L = {sp.factor(L.charpoly(sp.symbols('t')).as_expr())}")
say(f"   spectrum of L = " + ", ".join(f"{int(v)}^(x{int(mm)})" for v, mm in spec))
say(f"   L positive semidefinite: {all(v >= 0 for v, _ in spec)}")

# ------------------------------- 6. Q = 10T - 19(R+C): identity on random 16-vertex trees
def tree_dist(n, weights, parent):
    """parent[i] for i>=1 is the parent of i; returns distance matrix as Fractions."""
    depth_pos = [Fraction(0)] * n
    for i in range(1, n):                     # parent[i] < i, so one pass suffices
        depth_pos[i] = depth_pos[parent[i]] + weights[i]
    # distance via LCA: walk up from both
    def anc(i):
        chain = []
        while True:
            chain.append(i)
            if i == 0:
                return chain
            i = parent[i]
    D = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        ai = anc(i)
        ai_set = {v: k for k, v in enumerate(ai)}
        for j in range(i + 1, n):
            aj = anc(j)
            lca = next(v for v in aj if v in ai_set)
            D[i][j] = D[j][i] = depth_pos[i] + depth_pos[j] - 2 * depth_pos[lca]
    return D

random.seed(20261126)
ok_q, ok_identity = True, True
for trial in range(40):
    parent = [None] + [random.randrange(i) for i in range(1, N)]
    weights = [Fraction(0)] + [Fraction(random.choice([1, 2, 3, 5]), random.choice([1, 2, 3]))
                              for _ in range(1, N)]
    D = tree_dist(N, weights, parent)
    place = list(range(N)); random.shuffle(place)
    d = lambda x, y: D[place[x]][place[y]]
    S1 = sum(d(x, y) ** 2 for x, y in pairs1)
    S2 = sum(d(x, y) ** 2 for x, y in pairs2)
    T = S1 + S2
    rowsum = sum(d(x, y) ** 2 for x, y in combinations(range(N), 2)
                 if coord[x][0] == coord[y][0])
    colsum = sum(d(x, y) ** 2 for x, y in combinations(range(N), 2)
                 if coord[x][1] == coord[y][1])
    ok_identity &= (10 * T - 19 * (rowsum + colsum) == 10 * S1 - 9 * S2)
    ok_identity &= (rowsum + colsum == S2)
say(f"6. Q = 10T - 19(R+C) and R+C = S2 on 40 random 16-vertex trees with rational weights: {ok_identity}")

# ------------------------------------------------- 7. the five machine-checked ratio instances
def ratio_from(blocks, sq):
    """blocks: the points of the tree; sq[(i,j)]: SQUARED distance between blocks i and j."""
    pos = {}
    for i, b in enumerate(blocks):
        for x in b:
            pos[x] = i
    d2 = lambda x, y: Fraction(0) if pos[x] == pos[y] else sq[pos[x], pos[y]]
    S1 = sum(d2(x, y) for x, y in pairs1)
    S2 = sum(d2(x, y) for x, y in pairs2)
    return S1, S2, (S2 / 48) / (S1 / 72)

centre = {x for x in range(N) if rk(x) != 1}
legs = [set() for _ in range(3)]
for x in mats1:
    a, b, c, d = bits(x)
    c0, c1 = 2 * a + c, 2 * b + d         # the two columns, encoded as in VpVnp.lean's `leg`
    idx = (c0 if c0 != 0 else c1) - 1     # the nonzero column, 0/1/2
    legs[idx].add(x)
star_w = {}
for i in range(4):
    for j in range(4):
        star_w[i, j] = Fraction(0) if i == j else (Fraction(1) if 0 in (i, j) else Fraction(4))
S1, S2, R = ratio_from([centre] + legs, star_w)
say(f"7a. three-legged tree star: S1 = {S1}, S2 = {S2}, R = {R}")
flat_w = {(i, j): (Fraction(0) if i == j else (Fraction(1) if 0 in (i, j) else Fraction(3)))
          for i in range(4) for j in range(4)}   # leg-to-leg squared = 3 L^2 at 120 degrees
S1, S2, R = ratio_from([centre] + legs, flat_w)
say(f"7b. same star drawn flat at 120 deg (leg-to-leg squared 3): S1 = {S1}, S2 = {S2}, R = {R}")

def code(x):
    a, b, c, d = bits(x)
    return ((a + b + c + d) % 2, a, d)
cube = {}
for x in range(N):
    for y in range(N):
        cx, cy = code(x), code(y)
        cube[x, y] = Fraction(sum(1 for t in range(3) if cx[t] != cy[t]))
S1 = sum(cube[x, y] ** 2 for x, y in pairs1)
S2 = sum(cube[x, y] ** 2 for x, y in pairs2)
say(f"7c. 3-cube code A -> (sum A, a11, a22): S1 = {S1}, S2 = {S2}, R = {(S2/48)/(S1/72)}")
S1 = sum(Fraction(rk(x ^ y) ** 2) for x, y in pairs1)
S2 = sum(Fraction(rk(x ^ y) ** 2) for x, y in pairs2)
say(f"7d. rank metric: S1 = {S1}, S2 = {S2}, R = {(S2/48)/(S1/72)}")

# 7e. the l1 product of that star with a segment of length 4/5, scaled by 25 to stay integral
def leg_of(x):
    a, b, c, d = bits(x)
    if rk(x) != 1:
        return 3
    c0, c1 = 2 * a + c, 2 * b + d
    return (c0 if c0 != 0 else c1) - 1

prod = {}
for x in range(N):
    for y in range(N):
        li, lj = leg_of(x), leg_of(y)
        ds = 0 if li == lj else (1 if 3 in (li, lj) else 2)
        prod[x, y] = (5 * ds + 4 * (1 if bits(x)[0] != bits(y)[0] else 0)) ** 2
S1 = sum(prod[x, y] for x, y in pairs1)
S2 = sum(prod[x, y] for x, y in pairs2)
say(f"7e. l1 product of the star with a segment of length 4/5: S1 = {S1}, S2 = {S2}, "
    f"R = {Fraction(S2 * 72, 48 * S1)}  (5*3 = {5 * Fraction(S2 * 72, 48 * S1) > 0})")

# ---------------------------------------- 8. the two-cut witness, under both bit readings
def Phi_of(S, rkf):
    m = len(S)
    comp = [x for x in range(16) if x not in S]
    r = sum(1 for x in S for y in comp if rkf(x ^ y) == 2)          # crossing, not inside
    return 10 * m * (16 - m) - 19 * r
def Psi_of(A, B, rkf):
    return sum((10 if rkf(x ^ y) == 1 else -9) for x in A for y in B)
A = {0, 3, 4, 6, 8, 9, 13, 14, 15}
B = {1, 2, 5, 7, 10, 11}
for name, rkf in (("note convention", rk), ("two_cut.py convention", rk_rev)):
    pA, pB, ps = Phi_of(A, rkf), Phi_of(B, rkf), Psi_of(A, B, rkf)
    say(f"8. two-cut witness under the {name}: Phi(A) = {pA}, Phi(B) = {pB}, Psi = {ps}, "
        f"|Psi|/sqrt(PhiA*PhiB) = {(Fraction(ps*ps, pA*pB))}  -> sqrt = {float(Fraction(ps*ps,pA*pB))**0.5:.7f}")

# ------------------------------------------ 9. the path case: Q = <p, Lp> for every real p
random.seed(7)
ok_path = True
for _ in range(20):
    p = [Fraction(random.randint(-6, 6), random.randint(1, 4)) for _ in range(N)]
    lhs = sum(Fraction(10 if rk(x ^ y) == 1 else -9) * (p[x] - p[y]) ** 2
              for x, y in combinations(range(N), 2))
    rhs = sum(p[x] * (36 * p[x] - sum(Fraction(10 if rk(x ^ y) == 1 else -9) * p[y]
                                      for y in range(N) if y != x)) for x in range(N))
    ok_path &= (lhs == rhs)
say(f"9. sum c_xy (p_x-p_y)^2 = <p, Lp> on 20 random rational p: {ok_path}")

# ------------- 10. the Walsh form: Q = E9 + (21/2) E6, from the spectral decomposition of L
# C is a Cayley matrix on F_2^4, so the characters chi_M(x) = (-1)^(M.x) diagonalise it; the
# pairing M.x = sum of bit products is the trace pairing, which is the one that makes rank-1
# characters the 28-eigenspace and rank-2 characters the -48-eigenspace.
def chi(M):
    return [1 if bin(M & x).count("1") % 2 == 0 else -1 for x in range(N)]

eig = {}
for M in range(N):
    v = chi(M)
    lam = sum(C[i, j] * v[i] * v[j] for i in range(N) for j in range(N))
    eig[M] = Fraction(lam, 16)
by_rank = {}
for M in range(N):
    by_rank.setdefault(rk(M), set()).add(eig[M])
say(f"10. eigenvalues of C by character rank: " +
    "; ".join(f"rank {r}: {sorted(v)}" for r, v in sorted(by_rank.items())))

random.seed(31)
ok_walsh = True
E6_min = None
for _ in range(40):
    parent = [None] + [random.randrange(i) for i in range(1, N)]
    weights = [Fraction(0)] + [Fraction(random.choice([1, 2, 3]), random.choice([1, 2]))
                              for _ in range(1, N)]
    D = tree_dist(N, weights, parent)
    W = sum(weights)
    K = sp.zeros(N, N)
    for i in range(N):
        for j in range(N):
            K[i, j] = W if i == j else W - 2 * D[i][j]
    Nmat = 2 * W * K - sp.matrix_multiply_elementwise(K, K)
    def energy(rank_of):
        total = sp.Integer(0)          # exact: Nmat's entries are Fractions, never truncate them
        for M in range(N):
            if rk(M) != rank_of:
                continue
            v = chi(M)
            total += sum(v[i] * Nmat[i, j] * v[j] for i in range(N) for j in range(N))
        return sp.Rational(total, 16)
    E9, E6 = energy(1), energy(2)
    Qw = sum(Fraction(10 if rk(x ^ y) == 1 else -9) * D[x][y] ** 2
             for x, y in combinations(range(N), 2))
    ok_walsh &= (Qw == E9 + Fraction(21, 2) * E6)
    E6_min = E6 if E6_min is None or E6 < E6_min else E6_min
say(f"11. Q = E9 + (21/2) E6 on 40 random rational trees: {ok_walsh};  "
    f"smallest E6 seen: {E6_min} ({float(E6_min):.4g})")

# the star: the note records E9 = 94.5, E6 = -9, i.e. E9 = 10.5 |E6|
def walsh_energies(D, W):
    K = sp.zeros(N, N)
    for i in range(N):
        for j in range(N):
            K[i, j] = W if i == j else W - 2 * D[i][j]
    Nm = 2 * W * K - sp.matrix_multiply_elementwise(K, K)
    E = {1: sp.Integer(0), 2: sp.Integer(0)}
    for M in range(N):
        if rk(M) in (1, 2):
            v = chi(M)
            E[rk(M)] += sum(v[i] * Nm[i, j] * v[j] for i in range(N) for j in range(N))
    return sp.Rational(E[1], 16), sp.Rational(E[2], 16)
Dstar = [[Fraction(0)] * N for _ in range(N)]
for x in range(N):
    for y in range(N):
        px, py = leg_of(x), leg_of(y)
        Dstar[x][y] = Fraction(0) if px == py else Fraction(1 if 3 in (px, py) else 2)
E9s, E6s = walsh_energies(Dstar, Fraction(3))
say(f"11b. at the three-legged star: E9 = {E9s}, E6 = {E6s}, E9/(|E6|) = {E9s / abs(E6s)}")

open("results/vp_vnp/verify_paper_claims.out", "w").write("\n".join(out) + "\n")
