"""Exact active-set solver for S, and an independent verifier of a certificate.

Exact S:  min sum_r lam_r ||w^r||^2  s.t.  A w >= d     (A[q,(r,j)] = lam_r p^r_{j-q})
Dual:     max_{z>=0}  g(z) = z.d - (1/4) sum_r lam_r || z*p^r ||^2
Stationarity: w^r_j = (z*p^r)_j / 2 ;  grad g = d - A w.
Active-set method on the support of z, with exact Fractions.
"""
from fractions import Fraction as F
from exact import matvec_build, Kmat, solve_linear, w_from_z, covering_slack, primal_value, dual_value


def exact_S(m, kernels, lam, L, support=None, maxit=200):
    R = len(kernels)
    N = L * m
    A, d = matvec_build(m, kernels, lam, L)
    n = N + 1
    S0 = set(support) if support else {0}
    for _ in range(maxit):
        S = sorted(S0)
        M = Kmat(A, lam, R, N, S)
        rhs = [2 * d[q] for q in S]
        zs = solve_linear(M, rhs)
        if zs is None:
            # singular: drop the last constraint
            if len(S) > 1:
                S0 = set(S[:-1])
                continue
            return None
        z = [F(0)] * n
        for i, q in enumerate(S):
            z[q] = zs[i]
        if any(v < 0 for v in z):
            neg = min(range(n), key=lambda q: z[q])
            S0.discard(neg)
            if not S0:
                return None
            continue
        w = w_from_z(m, kernels, L, z, N)
        rows = [sum(A[q][e] * w[e] for e in range(len(w))) for q in range(n)]
        viol = [(d[q] - rows[q], q) for q in range(n) if rows[q] < d[q]]
        if viol:
            viol.sort(reverse=True)
            S0.add(viol[0][1])
            if len(S0) > n:
                return None
            continue
        pv = primal_value(kernels, lam, w, N)
        dv = dual_value(m, kernels, lam, L, d, z, N)
        assert pv == dv, (pv, dv)
        return dict(S=pv, z=z, w=w, slack=covering_slack(m, kernels, lam, L, w, N), d=d, A=A)
    return None
