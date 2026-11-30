"""Exact rational certification of an admissible system and of its S.

Given rational kernels p^r (Fraction, length m), rational weights lam, and L:
  N = L*m ; free unknowns w^r_j, 0<=j<N ; w^r_j = 1 for j >= N.
  covering rows q = 0..N:   sum_r lam_r sum_i p^r_i w^r_{q+i} >= 1
  S = min  sum_r lam_r sum_{j<N} (w^r_j)^2  over covering-feasible w.
Certification produced here:
  * a rational primal point w with every covering row verified exactly;
  * a rational dual z >= 0 with the dual value d.z - (1/4)||A^T z||^2 equal to
    the primal value  sum_r lam_r ||w^r||^2 , which pins S exactly.
Coordinates are scaled: v^r_j = sqrt(lam_r) w^r_j is irrational in general, so we
keep the exact problem in the ORIGINAL w variables:
  min  sum_r lam_r ||w^r||^2  s.t.  A w >= d,   A[q,(r,j)] = lam_r p^r_{j-q}
Dual (weighted): stationarity gives  w^r = (A^T z)^r / (2 lam_r), i.e.
  w^r_j = sum_q z_q p^r_{j-q} / 2   (the lam cancels),  so w is z-only.
Dual value: sum_q z_q d_q - (1/4) sum_r lam_r || (z*p^r) ||^2 ... careful, see below.
"""
from fractions import Fraction as F


def matvec_build(m, kernels, lam, L):
    R = len(kernels)
    N = L * m
    # A as list of rows, each a dict-free dense list over (r,j)
    A = [[F(0)] * (R * N) for _ in range(N + 1)]
    d = [F(1)] * (N + 1)
    for r in range(R):
        p = kernels[r]
        for i in range(m):
            if p[i] == 0:
                continue
            for q in range(N + 1):
                j = q + i
                if j < N:
                    A[q][r * N + j] += lam[r] * p[i]
                else:
                    d[q] -= lam[r] * p[i]
    return A, d


def apply_A(A, w, e):
    """(A w)_q = sum_q A[q,e] w_e."""
    return [sum(A[q][e] * w[e] for e in range(len(w))) for q in range(len(A))]


def Kmat(A, lam, R, N, sup):
    """K[a][b] = sum_e A[a][e] A[b][e] / W_e,  W_e = lam_r on block r.
    This is the metric-corrected Gram matrix:  (A W^{-1} A^T)[a][b].
    The optimal-support system for the dual multipliers is  K_S z_S = 2 d_S."""
    W = []
    for r in range(R):
        W += [lam[r]] * N
    return [[sum(A[a][e] * A[b][e] / W[e] for e in range(len(W))) for b in sup] for a in sup]


def solve_linear(M, rhs):
    """Exact Gaussian elimination with Fractions.  Returns None if singular."""
    n = len(M)
    A = [row[:] + [rhs[i]] for i, row in enumerate(M)]
    for c in range(n):
        piv = None
        for r in range(c, n):
            if A[r][c] != 0:
                piv = r
                break
        if piv is None:
            return None
        A[c], A[piv] = A[piv], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [A[r][k] - f * A[c][k] for k in range(n + 1)]
    return [A[i][n] for i in range(n)]


def w_from_z(m, kernels, L, z, N):
    """w^r_j = sum_q z_q p^r_{j-q} / 2 ,  0 <= j < N."""
    R = len(kernels)
    w = [F(0)] * (R * N)
    for r in range(R):
        p = kernels[r]
        for j in range(N):
            s = F(0)
            for i in range(m):
                q = j - i
                if 0 <= q <= N:
                    s += z[q] * p[i]
            w[r * N + j] = s / 2
    return w


def dual_value(m, kernels, lam, L, d, z, N):
    """sum_q z_q d_q - (1/4) sum_r lam_r ||z * p^r||^2  (exact)."""
    R = len(kernels)
    val = sum(z[q] * d[q] for q in range(N + 1))
    quad = F(0)
    for r in range(R):
        p = kernels[r]
        s = F(0)
        for j in range(N):
            t = F(0)
            for i in range(m):
                q = j - i
                if 0 <= q <= N:
                    t += z[q] * p[i]
            s += t * t
        quad += lam[r] * s
    return val - quad / 4


def primal_value(kernels, lam, w, N):
    R = len(kernels)
    return sum(lam[r] * sum(w[r * N + j] ** 2 for j in range(N)) for r in range(R))


def covering_slack(m, kernels, lam, L, w, N):
    """original-form check: min over q of  sum_r lam_r sum_i p^r_i w^r_{q+i} - 1."""
    R = len(kernels)
    worst = None
    for q in range(N + 1):
        tot = F(0)
        for r in range(R):
            for i in range(m):
                j = q + i
                val = w[r * N + j] if j < N else F(1)
                tot += lam[r] * kernels[r][i] * val
        e = tot - 1
        if worst is None or e < worst[0]:
            worst = (e, q)
    return worst


def certify(m, kernels, lam, L, z_float=None, verbose=True):
    R = len(kernels)
    N = L * m
    A, d = matvec_build(m, kernels, lam, L)
    out = {}
    out['A'] = A
    out['d'] = d
    # candidate support from the float dual
    zf = z_float
    n = N + 1
    # try supports: all, then by float support decreasing
    if zf is not None:
        order = sorted(range(n), key=lambda q: -zf[q])
    else:
        order = list(range(n))
    best = None
    for k in range(1, n + 1):
        sup = sorted(order[:k])
        M = Kmat(A, lam, R, N, sup)
        rhs = [2 * d[q] for q in sup]
        zs = solve_linear(M, rhs)
        if zs is None:
            continue
        z = [F(0)] * n
        for idx, q in enumerate(sup):
            z[q] = zs[idx]
        if any(v < 0 for v in z):
            continue
        w = w_from_z(m, kernels, L, z, N)
        ks = covering_slack(m, kernels, lam, L, w, N)
        if ks[0] < 0:
            continue
        pv = primal_value(kernels, lam, w, N)
        dv = dual_value(m, kernels, lam, L, d, z, N)
        if pv == dv:
            best = (z, w, pv, ks)
            break
    if best is None:
        return None
    z, w, S, ks = best
    P = sum(lam[r] * sum(x * x for x in kernels[r]) for r in range(R))
    ab = P * (m + 2 * S - 2 * N)
    out.update(S=S, P=P, w=w, z=z, slack=ks, ab=ab, a=m * P, b=1 + 2 * (S - N) / m)
    if verbose:
        print("  m=%d L=%d N=%d R=%d" % (m, L, N, R))
        print("  S =", S, "=", float(S))
        print("  P =", P, "=", float(P))
        print("  a =", out['a'], float(out['a']), " b =", out['b'], float(out['b']))
        print("  ab =", out['ab'], "=", float(out['ab']), " >= 8/9 ?", out['ab'] >= F(8, 9))
        print("  min covering slack =", ks, " z >= 0:", all(v >= 0 for v in z))
    return out
