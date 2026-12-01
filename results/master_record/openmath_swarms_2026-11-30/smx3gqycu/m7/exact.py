"""Exact certification.

Weak duality, in the b-form (b=w-1 supported on [0,N-1], rows c_q=E_r(p^r*b^r)_q>=0):
   for every mu>=0 :   S - N >= -(1/4) sum_r lam_r sum_{j<N} ((E^r mu)_j - 2)^2 =: -res/4
   for every feasible w: S - N <= sum_r lam_r sum_{j<N} (w^r_j - 1)^2 + 2 sum_r lam_r sum (w^r_j-1)
Put w^r_j = (E^r mu)_j/2.  If w is feasible (all rows c_q>=0) and
cost(w) == -res/4, then S = N - res/4 exactly, hence
   ab = P*(m + 2(S-N)) = P*(m - res/2)   exactly.
Everything below is Fraction arithmetic.
"""
from fractions import Fraction as Fr


def emats_exact(m, N, kernels):
    """E[r][j][k]: (E^r mu)_j = sum_k E[r][j][k] mu_k, k=0..N."""
    out = []
    for p in kernels:
        E = [[Fr(0)] * (N + 1) for _ in range(N)]
        for j in range(N):
            for i in range(m):
                k = j - i
                if 0 <= k <= N and p[i] != 0:
                    E[j][k] += p[i]
        out.append(E)
    return out


def gram(Es, lams, N):
    """G = sum_r lam_r E^r^T E^r (N+1 x N+1), h = sum_r lam_r E^r^T 1 (N+1)."""
    n = N + 1
    G = [[Fr(0)] * n for _ in range(n)]
    h = [Fr(0)] * n
    for E, lam in zip(Es, lams):
        for j in range(N):
            row = E[j]
            nz = [(k, c) for k, c in enumerate(row) if c != 0]
            for k1, c1 in nz:
                h[k1] += lam * c1
                for k2, c2 in nz:
                    G[k1][k2] += lam * c1 * c2
    return G, h


def solve_exact(A, b):
    """Gaussian elimination with Fractions; A square nonsingular."""
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        piv = None
        for r in range(c, n):
            if M[r][c] != 0:
                piv = r
                break
        if piv is None:
            raise ZeroDivisionError("singular")
        M[c], M[piv] = M[piv], M[c]
        inv = M[c][c]
        M[c] = [x / inv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


def certify_system(m, L, kernels, lams, mu_float, support_tol=1e-11):
    """Exact S and F, with the primal-dual identity checked."""
    N = L * m
    kernels = [tuple(Fr(x) for x in p) for p in kernels]
    lams = [Fr(x) for x in lams]
    Es = emats_exact(m, N, kernels)
    G, h = gram(Es, lams, N)
    S_sup = [k for k in range(N + 1) if abs(mu_float[k]) > support_tol]
    A = [[G[i][j] for j in S_sup] for i in S_sup]
    b = [2 * h[i] for i in S_sup]
    muS = solve_exact(A, b)
    mu = [Fr(0)] * (N + 1)
    for i, k in enumerate(S_sup):
        mu[k] = muS[i]
    # primal candidate
    w = []
    res = Fr(0)
    for r in range(len(kernels)):
        wr = []
        for j in range(N):
            e = sum((Es[r][j][k] * mu[k] for k in range(N + 1)), Fr(0))
            wr.append(e / 2)
            res += lams[r] * (e - 2) ** 2
        w.append(wr)
    # primal cost and feasibility
    cost = Fr(0)
    for r in range(len(kernels)):
        cost += lams[r] * sum(((x - 1) ** 2 + 2 * (x - 1)) for x in w[r])
    rows = []
    for q in range(N + 1):
        v = Fr(0)
        for r in range(len(kernels)):
            s = Fr(0)
            for i in range(m):
                if q + i < N:
                    s += kernels[r][i] * (w[r][q + i] - 1)
            v += lams[r] * s
        rows.append(v)
    P = sum(lams[r] * sum(x * x for x in kernels[r]) for r in range(len(kernels)))
    Fv = P * (m - res / 2)
    ok = dict(mu_nonneg=all(x >= 0 for x in mu),
              feasible=all(x >= 0 for x in rows),
              identity=(cost == -res / 4))
    return dict(N=N, mu=mu, w=w, res=res, S=N - res / 4, cost=N + cost,
                P=P, F=Fv, ok=ok, minrow=min(rows), nmu=len(S_sup))
