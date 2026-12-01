"""Core numeric machinery for the floor question, m = 5, 6.

Model (derived and checked against the m=4 reflected-lift rail, ab = 80/81):
  m window length, L >= 1, N = L*m.
  R components, weights lam_r > 0 sum 1, kernels p^r symmetric length m.
  free variables w^r_j for j = 0..N-1 ; w^r_j = 1 for j >= N.
  covering: for every q in 0..N :  sum_r lam_r sum_i p^r_i w^r_{q+i} >= 1
  S = min sum_r lam_r sum_{j<N} (w^r_j)^2  subject to covering
    = max over z >= 0 of  d.z - (1/4)||A^T z||^2 ,  A[q,(r,j)] = lam_r p^r_{j-q}
      d_q = 1 - c_q,  c_q = sum_r lam_r sum_{i: q+i >= N} p^r_i
  P = sum_r lam_r sum_i (p^r_i)^2 ; ab = P*(m + 2S - 2N).
"""
import numpy as np
from scipy.optimize import minimize


def build(m, kernels, lam, L):
    """A (N+1, R*N) and d (N+1,)."""
    R = len(kernels)
    N = L * m
    A = np.zeros((N + 1, R * N))
    d = np.ones(N + 1)
    for q in range(N + 1):
        c = 0.0
        for r in range(R):
            for i in range(m):
                j = q + i
                if j < N:
                    A[q, r * N + j] += lam[r] * kernels[r][i]
                else:
                    c += lam[r] * kernels[r][i]
        d[q] = 1.0 - c
    return A, d


def solve_S(A, d):
    """Dual QP: max d.z - (1/4)||A^T z||^2 over z>=0.  Returns (S, z)."""
    n = A.shape[0]
    AAt = A @ A.T

    def f(z):
        return -(d @ z - 0.25 * (z @ AAt @ z))

    def g(z):
        return -(d - 0.5 * AAt @ z)

    best = (np.inf, None)
    for start in (np.zeros(n), np.ones(n), np.full(n, 0.5)):
        res = minimize(f, start, jac=g, bounds=[(0, None)] * n, method='L-BFGS-B',
                       options=dict(maxiter=500, ftol=1e-16, gtol=1e-14))
        if res.fun < best[0]:
            best = (res.fun, res.x)
    z = best[1]
    z = np.maximum(z, 0.0)
    S = float(d @ z - 0.25 * np.linalg.norm(A.T @ z) ** 2)
    return S, z


def ab_of(S, m, kernels, lam, N):
    P = 0.0
    for r, p in enumerate(kernels):
        P += lam[r] * sum(x * x for x in p)
    return P * (m + 2.0 * S - 2 * N), P


def evaluate(m, kernels, lam, L, want_z=False):
    N = L * m
    A, d = build(m, kernels, lam, L)
    S, z = solve_S(A, d)
    ab, P = ab_of(S, m, kernels, lam, N)
    a = m * P
    b = 1.0 + 2.0 * (S - N) / m
    out = dict(ab=ab, S=S, P=P, a=a, b=b, N=N, m=m, L=L)
    if want_z:
        out['z'] = z
        out['A'] = A
        out['d'] = d
    return out
