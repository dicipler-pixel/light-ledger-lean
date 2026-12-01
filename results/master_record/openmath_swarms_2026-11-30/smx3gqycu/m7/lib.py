"""Machinery for the floor question.

Setup (L, m, N=L*m).  Variables w^r_j, r<R, j<N.  Rows q=0..N:
   sum_r lam_r sum_i p^r_i W^r(q+i) >= 1,  W^r(j)=w^r_j (j<N), 1 (j>=N).
With b^r = w^r - 1 (supported on [0,N-1]) the rows are exactly
   c_q = E_r (p^r*b^r)_q >= 0     (q=0..N; row q=N is trivial)
and  S - N = min E_r sum_{j<N} ((b^r_j)^2 + 2 b^r_j).

Dual (exact, strong duality by Slater: b=c>0 is strictly feasible):
   S - N = -(1/4) * min_{mu>=0} E_r sum_{j<N} ((E^r mu)_j - 2)^2,
   (E^r mu)_j = sum_{i=0}^{m-1} p^r_i mu_{j-i}   (mu_k read as 0 outside [0,N]).

Certificate for a system: rational mu>=0, w^r_j = (E^r mu)_j/2.  If the rows
c_q>=0 hold exactly and cost(w) == -res/4 exactly, then S = N - res/4.
"""
from fractions import Fraction as Fr
import numpy as np


# ---------------- float side ----------------
def Emats(m, N, kernels):
    """E^r, shape (N, N+1): (E mu)_j = sum_i p_i mu_{j-i}, 0<=j-i<=N."""
    out = []
    for p in kernels:
        E = np.zeros((N, N + 1))
        for j in range(N):
            for i in range(m):
                k = j - i
                if 0 <= k <= N:
                    E[j, k] += p[i]
        out.append(E)
    return out


def nnls_res(m, N, kernels, lams):
    """min_{mu>=0} sum_r lam_r ||E^r mu - 2||^2 ; returns (mu, res).

    res is recomputed from the definition, never taken from the solver.
    Bounded-variable least squares (BVLS) is used: scipy's nnls diverges on
    degenerate data here (zero leading entries of the kernel)."""
    from scipy.optimize import lsq_linear
    mats = Emats(m, N, kernels)
    A = np.vstack([np.sqrt(l) * E for l, E in zip(lams, mats)])
    rhs = np.concatenate([2.0 * np.sqrt(l) * np.ones(N) for l in lams])
    sol = lsq_linear(A, rhs, bounds=(0.0, np.inf), method='bvls',
                     tol=1e-14, max_iter=20000)
    mu = np.maximum(sol.x, 0.0)
    res = sum(float(l) * float(np.sum((E @ mu - 2.0) ** 2))
              for l, E in zip(lams, mats))
    return mu, res


def primal_slsqp(m, N, kernels, lams):
    """Solve the primal QP independently (cross-check of the dual value).

    min E_r sum_{j<N} (w^2)  s.t.  rows c_q>=0 , w=1 past N.  Returns cost-N."""
    from scipy.optimize import minimize
    R = len(kernels)
    n = R * N

    def idx(r, j):
        return r * N + j

    def obj(x):
        return sum(lams[r] * sum(x[idx(r, j)] ** 2 for j in range(N))
                   for r in range(R))

    def rows(x):
        out = []
        for q in range(N + 1):
            v = 0.0
            for r in range(R):
                s = 0.0
                for i in range(m):
                    if q + i < N:
                        s += kernels[r][i] * (x[idx(r, q + i)] - 1)
                v += lams[r] * s
            out.append(v)
        return np.array(out)

    x0 = 2.0 * np.ones(n)
    res = minimize(obj, x0, method='SLSQP',
                   constraints=[{'type': 'ineq', 'fun': rows}],
                   options=dict(ftol=1e-14, maxiter=3000))
    return res.fun - N, rows(res.x).min()


def floor_value(m, L, kernels, lams):
    """F = P*(m + 2(S-N)) at this system (float).  N=L*m."""
    N = L * m
    _, res = nnls_res(m, N, kernels, lams)
    P = sum(l * sum(x * x for x in p) for l, p in zip(lams, kernels))
    return P * (m - res / 2.0), P, res


# ---------------- exact side ----------------
def Eexact(m, N, p):
    """list of rows: row j is dict k->coef for mu_k."""
    rows = []
    for j in range(N):
        row = {}
        for i in range(m):
            k = j - i
            if 0 <= k <= N and p[i] != 0:
                row[k] = row.get(k, Fr(0)) + p[i]
        rows.append(row)
    return rows


def certify(m, L, kernels, lams, mu):
    """kernels/lams/mu: Fractions.  Returns dict with exact S, P, F, checks."""
    N = L * m
    R = len(kernels)
    assert len(lams) == R
    # res = sum_r lam_r sum_j ((E^r mu)_j - 2)^2
    res = Fr(0)
    W = []
    for r in range(R):
        rows = Eexact(m, N, kernels[r])
        wr = []
        for j in range(N):
            e = sum((c * mu[k] for k, c in rows[j].items()), Fr(0))
            wr.append(e)
            res += lams[r] * (e - 2) ** 2
        W.append([x / 2 for x in wr])
    Sn = res / 4                     # = N - S
    # primal cost
    cost = Fr(0)
    for r in range(R):
        cost += lams[r] * sum((x - 1) ** 2 + 2 * (x - 1) for x in W[r])
    # feasibility of rows c_q = E_r (p^r * b^r)_q, b = w-1, extended by 0
    rowsmin = None
    for q in range(N + 1):
        val = Fr(0)
        for r in range(R):
            b = [x - 1 for x in W[r]]
            s = Fr(0)
            for i in range(m):
                if q + i < N:
                    s += kernels[r][i] * b[q + i]
            val += lams[r] * s
        rowsmin = val if rowsmin is None else min(rowsmin, val)
    P = sum(lams[r] * sum(x * x for x in kernels[r]) for r in range(R))
    S = N - Sn
    return dict(N=N, res=res, S=N - res / 4, Sn=Sn, cost=cost, P=P,
                F=P * (m + 2 * (S - N)), minrow=rowsmin, w=W,
                tight=(cost == -res / 4), feasible=(rowsmin >= 0))
