"""Fast evaluation of F = P*(m + 2(S-N)) via the NNLS dual.

The kernel enters E(p) = sum_i p_i A_i linearly, so for the m=5/6 two-parameter
families E(s,t) = A2 + s*(A0+Am-1-2A2) + t*(A1+Am-2-2A2) is affine, and
   G(s,t) = E^T E,  h(s,t) = E^T 1
are (entrywise) quadratic resp. linear in (s,t).  Mixtures add these with
weights lam_r.  res(mu) = mu^T G mu - 4 h^T mu + 4N.
Lawson-Hanson NNLS on the small system then gives the exact dual value
   S - N = -res/4 ,  F = P*(m - res/2).
"""
import numpy as np


class Fam:
    """family of symmetric kernels of length m with d parameters, affine in them."""

    def __init__(self, m, N):
        self.m, self.N = m, N
        # shift matrices A_i: (A_i mu)_j = mu_{j-i}, 0<=j-i<=N
        self.A = np.zeros((m, N, N + 1))
        for i in range(m):
            for j in range(N):
                k = j - i
                if 0 <= k <= N:
                    self.A[i, j, k] = 1.0

    def coeffs(self, params):
        """E(params) = sum_k params_lin -> basis functions. Return list of (name, coef)
        for the affine representation E = sum_l w_l * M_l with M_l fixed matrices.
        Here: params (s,t) with the symmetric kernel (s,t,u,...,t,s), u=1-2s-2t."""
        m = self.m
        A = self.A
        M = []
        # constant part: u = 1 - 2s - 2t  -> A_middle
        mid = (m - 1) // 2.0
        # basis: M0 = A_mid ; M1 = A_0 + A_{m-1} - 2 A_mid ; M2 = A_1 + A_{m-2} - 2 A_mid
        M0 = A[int(mid)].copy() if m % 2 == 1 else 0.5 * (A[m // 2 - 1] + A[m // 2])
        if m % 2 == 1:
            M1 = A[0] + A[m - 1] - 2 * A[int(mid)]
            if m >= 3:
                M2 = A[1] + A[m - 2] - 2 * A[int(mid)]
            else:
                M2 = np.zeros_like(M0)
        else:
            M1 = A[0] + A[m - 1] - 2 * M0
            M2 = A[1] + A[m - 2] - 2 * M0
        return M0, M1, M2


def basis_forms(m, N):
    """Return G0,G1,G2 (quadratic in (s,t)), h0,h1,h2, and kernel-square coeffs."""
    fam = Fam(m, N)
    M0, M1, M2 = fam.coeffs(None)
    Ms = [M0, M1, M2]
    G = [[Ms[a].T @ Ms[b] for b in range(3)] for a in range(3)]
    one = np.ones(N)
    h = [Ms[a].T @ one for a in range(3)]
    return G, h


def build_GH(G, h, terms, Pm):
    """terms: list of (lam, s, t).  Returns Gtot, htot, P."""
    n = G[0][0].shape[0]
    Gt = np.zeros((n, n))
    ht = np.zeros(n)
    P = 0.0
    for lam, s, t in terms:
        Gt += lam * (G[0][0] + s * (G[0][1] + G[1][0]) + t * (G[0][2] + G[2][0])
                     + s * s * G[1][1] + t * t * G[2][2]
                     + s * t * (G[1][2] + G[2][1]))
        ht += lam * (h[0] + s * h[1] + t * h[2])
        P += lam * Pm(s, t)
    return Gt, ht, P


def make_P(m):
    if m % 2 == 1:
        mid = (m - 1) // 2
        def P(s, t):
            u = 1 - 2 * s - 2 * t
            return 2 * s * s + 2 * t * t + u * u
    else:
        def P(s, t):
            u = 0.5 - s - t
            return 2 * s * s + 2 * t * t + 2 * u * u
    return P


def lh_nnls(G, h, N, mu0=None, tol=1e-13, maxit=200):
    """min_{mu>=0} mu^T G mu - 4 h^T mu + 4N   (res).  Lawson-Hanson."""
    n = G.shape[0]
    mu = np.zeros(n) if mu0 is None else mu0.copy()
    P = []
    for _ in range(maxit):
        grad = 2 * (G @ mu) - 4 * h        # d res/d mu
        w = -grad                          # want mu_j > 0 where w_j > 0
        cand = [j for j in range(n) if j not in P and w[j] > tol * max(1.0, np.abs(w).max())]
        if not cand:
            break
        P.append(max(cand, key=lambda j: w[j]))
        for _ in range(maxit):
            GP = G[np.ix_(P, P)]
            try:
                z = np.linalg.solve(GP, 2 * h[P])
            except np.linalg.LinAlgError:
                z = np.linalg.lstsq(GP, 2 * h[P], rcond=None)[0]
            if np.all(z > 0):
                mu[P] = z
                break
            # line search from mu toward z over the passive set
            zfull = mu.copy()
            zfull[P] = z
            d = zfull - mu
            neg = [i for i in P if d[i] < -1e-18]
            if not neg:
                mu[P] = np.maximum(z, 0)
                break
            alpha = min(mu[i] / -d[i] for i in neg)
            mu = mu + alpha * d
            drop = [i for i in P if mu[i] <= 1e-14]
            for i in drop:
                P.remove(i)
                mu[i] = 0.0
            if not P:
                break
    res = float(mu @ (G @ mu) - 4 * h @ mu + 4 * N)
    return mu, res
