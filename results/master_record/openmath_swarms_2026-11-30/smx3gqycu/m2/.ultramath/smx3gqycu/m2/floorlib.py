"""Exact machinery for the floor question.  N = L*m.

Primal:  S = min sum_r lam_r ||w^r||^2  s.t.  sum_r lam_r (p^r * w^r)_q >= 1  for q in [0,N),
         w^r_j = 1 for j >= N.
Dual:    S = max_{y>=0} [ y.b - y^T M y/4 ],  M = sum_r lam_r C_r C_r^T,
         b_q = sum_r lam_r sum_{i:q+i<N} p^r_i,   (C_r)_{q,j} = p^r_{j-q}.
Deficit: D := N - S = min_{z>=0} sum_r lam_r || p^r * z - 1 ||^2   (z = y/2).
Verification: w^r = C_r^T z = (p^r reversed-conv z), exact.
"""
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import nnls

def conv_res(p, z):
    """(p*z)_i = sum_j p[i-j] z_j, i,j in [0,N)."""
    N = len(z); m = len(p)
    return [sum(p[i-j]*z[j] for j in range(max(0,i-m+1), i+1)) for i in range(N)]

def primal_w(p, z, N):
    """w^r = C^T z, i.e. w_j = sum_q C_{q,j} z_q = sum_i p_i z_{j-i} = (p*z)_j."""
    m = len(p)
    return [sum(p[i]*z[j-i] for i in range(m) if 0 <= j-i < N) for j in range(N)]

def solve_exact(Am, bv):
    n = len(bv)
    if n == 0: return []
    A = [[Am[i][j] for j in range(n)]+[bv[i]] for i in range(n)]
    for c in range(n):
        piv = None
        for r in range(c, n):
            if A[r][c] != 0: piv = r; break
        if piv is None: raise ZeroDivisionError("singular")
        A[c], A[piv] = A[piv], A[c]
        pv = A[c][c]
        A[c] = [x/pv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [A[r][j]-f*A[c][j] for j in range(n+1)]
    return [A[i][n] for i in range(n)]

def exact_D(kernels, lam, L):
    R = len(kernels); m = len(kernels[0]); N = L*m
    rows = []   # rows of A: (r, i) -> vector over j : p^r[i-j]
    for r in range(R):
        for i in range(N):
            rows.append([kernels[r][i-j] if 0 <= i-j < m else Fr(0) for j in range(N)])
    # float nnls, weighted
    Aw = np.zeros((R*N, N)); rw = np.zeros(R*N)
    for a,(r,i) in enumerate([(r,i) for r in range(R) for i in range(N)]):
        s = float(lam[r])**0.5
        for j in range(N): Aw[a,j] = s*float(rows[a][j])
        rw[a] = s
    zfl, res = nnls(Aw, rw)
    supp = [j for j in range(N) if zfl[j] > 1e-9]
    def G(j,jp): return sum(lam[r]*sum(rows[r*N+i][j]*rows[r*N+i][jp] for i in range(N)) for r in range(R))
    def g(j):    return sum(lam[r]*sum(rows[r*N+i][j] for i in range(N)) for r in range(R))
    k = len(supp)
    zex = [Fr(0)]*N
    if k:
        Gm = [[G(supp[a],supp[b]) for b in range(k)] for a in range(k)]
        gv = [g(supp[a]) for a in range(k)]
        zs = solve_exact(Gm, gv)
        for a in range(k): zex[supp[a]] = zs[a]
    ok = all(zex[j] > 0 for j in supp)
    for j in range(N):
        grad = sum(G(j,jp)*zex[jp] for jp in range(N)) - g(j)
        if j in supp:
            if grad != 0: ok = False
        else:
            if grad < 0: ok = False
    # D exact
    D = Fr(0)
    for r in range(R):
        res_r = conv_res(kernels[r], zex)
        D += lam[r]*sum((x-1)*(x-1) for x in res_r)
    # independent primal check: w^r = C_r^T z ; covering sum_r lam_r (p^r*w^r)_q >= b_q, energy = N-D
    energy = Fr(0); cover_ok = True
    Ws = [primal_w(kernels[r], zex, N) for r in range(R)]
    for r in range(R):
        energy += lam[r]*sum(x*x for x in Ws[r])
    bvec = [sum(lam[r]*sum(kernels[r][i] for i in range(m) if q+i < N) for r in range(R)) for q in range(N)]
    for q in range(N):
        val = Fr(0)
        for r in range(R):
            w = Ws[r]
            val += lam[r]*(sum(kernels[r][i]*w[q+i] for i in range(m) if q+i < N)
                           + sum(kernels[r][i] for i in range(m) if q+i >= N))
        if val < 1: cover_ok = False; break
    if energy != N - D: ok = False; print("  !! primal energy mismatch", energy, N-D)
    if not cover_ok: ok = False; print("  !! covering violated")
    P = sum(lam[r]*sum(x*x for x in kernels[r]) for r in range(R))
    return D, P, zex, ok

def report(name, kernels, lam, L):
    m = len(kernels[0]); N = L*m
    D, P, z, ok = exact_D(kernels, lam, L)
    b = 1 - 2*D/m
    ab = P*(m-2*D)
    flag = 'ok' if ab >= Fr(8,9) else '*** BELOW 8/9 ***'
    print(f"{name[:34]:34s} m={m} L={L} N={N:2d} cert={int(ok)} D={float(D):.6f} D/m={float(D/m):.4f}"
          f" a={float(m*P):.4f} b={float(b):.5f} ab={float(ab):.6f} {flag}", flush=True)
    return D, P, ab, ok
