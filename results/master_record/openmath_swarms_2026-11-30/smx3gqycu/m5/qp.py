"""Fast and reference solvers for the S-QP."""
import numpy as np
from scipy.optimize import minimize


def build(m, kernels, lam, L):
    """A (N+1, R*N), d (N+1,).  Variables v^r_j = sqrt(lam_r) w^r_j so that
    sum_r lam_r ||w^r||^2 = ||v||^2 and the covering row is linear in v with
    coefficients sqrt(lam_r) p^r_i.  Then  S = max_{z>=0} d.z - (1/4)||A'z||^2."""
    R = len(kernels)
    N = L * m
    A = np.zeros((N + 1, R * N))
    dla = np.ones(N + 1)
    for r in range(R):
        p = kernels[r]
        sq = lam[r] ** 0.5
        for i in range(m):
            if p[i] == 0.0:
                continue
            c = sq * p[i]
            cf = lam[r] * p[i]
            for q in range(N + 1):
                j = q + i
                if j < N:
                    A[q, r * N + j] += c
                else:
                    dla[q] -= cf
    return A, dla


def solve_S_fast(A, d, iters=400, z0=None):
    """Dual QP  max d.z - (1/4) z' (A A') z  over z >= 0, by BB projected gradient.
    Returns (S, z)."""
    M = A @ A.T
    n = len(d)
    z = np.zeros(n) if z0 is None else z0.copy()
    Mz = M @ z
    g = d - 0.5 * Mz
    lmax = float(np.linalg.eigvalsh(M)[-1]) if n > 1 else float(M[0, 0])
    t = 1.0 / lmax if lmax > 1e-14 else 1.0
    for k in range(iters):
        zn = np.maximum(0.0, z + t * g)
        dzn = zn - z
        Mzn = M @ zn
        gn = d - 0.5 * Mzn
        sd = dzn @ dzn
        if sd < 1e-30:
            z, Mz, g = zn, Mzn, gn
            break
        yd = (gn - g) @ dzn
        t = -sd / yd if yd < -1e-18 else t
        z, Mz, g = zn, Mzn, gn
    S = float(d @ z - 0.25 * (z @ M @ z))
    return S, z


def solve_S_ref(A, d, nstart=3):
    n = A.shape[0]
    AAt = A @ A.T

    def f(z):
        return -(d @ z - 0.25 * (z @ AAt @ z))

    def g(z):
        return -(d - 0.5 * AAt @ z)

    best = (np.inf, None)
    starts = [np.zeros(n), np.ones(n), np.full(n, 0.5)]
    for start in starts[:nstart]:
        res = minimize(f, start, jac=g, bounds=[(0, None)] * n, method='L-BFGS-B',
                       options=dict(maxiter=2000, ftol=1e-18, gtol=1e-15))
        if res.fun < best[0]:
            best = (res.fun, res.x)
    z = np.maximum(best[1], 0.0)
    S = float(d @ z - 0.25 * np.linalg.norm(A.T @ z) ** 2)
    return S, z


def primal_from_z(A, d, z):
    """w = A'z/2 ; returns (w, min constraint slack)."""
    w = A.T @ z / 2.0
    return w, float(np.min(A @ w - d))
