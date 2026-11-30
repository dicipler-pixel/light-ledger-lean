"""Exact machinery for the floor question (v3: explicit dense matrices, exact).

Variables w^r_j (j<N); w^r_j = 1 for j>=N.
Covering rows q=0..N:  sum_{r,j<N} lam_r p^r_{j-q} w^r_j >= b_q,
   b_q = 1 - sum_r lam_r sum_{i: q+i>=N} p^r_i.
S = min sum_r lam_r sum_{j<N} (w^r_j)^2  =  max_{y>=0} b.y - (1/4) y^T M y,
   M = A D^{-1} A^T  (truncated!),   w^r_j = (1/2) sum_q y_q p^r_{j-q}.
Certificate: y>=0 rational, Aw>=b, complementary slackness, then S = b.y/2 = |D^{1/2}w|^2.
"""
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import minimize


def _p(p, k):
    return p[k] if 0 <= k < len(p) else Fr(0)


def matrices_exact(m, N, kerns, lams):
    R = len(kerns)
    cols = [(r, j) for r in range(R) for j in range(N)]
    A = []
    for q in range(N + 1):
        row = []
        for (r, j) in cols:
            row.append(lams[r] * _p(kerns[r], j - q))
        A.append(row)
    b = []
    for q in range(N + 1):
        s = Fr(0)
        for r in range(R):
            acc = Fr(0)
            for i in range(m):
                if q + i >= N:
                    acc += kerns[r][i]
            s += lams[r] * acc
        b.append(1 - s)
    return A, b, cols


def matrices_float(m, N, kerns, lams):
    R = len(kerns)
    A = np.zeros((N + 1, R * N))
    for q in range(N + 1):
        for r in range(R):
            for j in range(N):
                A[q, r * N + j] = float(lams[r]) * (float(kerns[r][j - q]) if 0 <= j - q < m else 0.0)
    b = np.zeros(N + 1)
    for q in range(N + 1):
        s = 0.0
        for r in range(R):
            acc = sum(float(kerns[r][i]) for i in range(m) if q + i >= N)
            s += float(lams[r]) * acc
        b[q] = 1 - s
    return A, b


def M_from_A(A, lams, N):
    n = A.shape[1]
    d = np.array([1.0 / float(lams[i // N]) for i in range(n)])
    return A @ np.diag(d) @ A.T


def dual_float(m, N, kerns, lams):
    A, b = matrices_float(m, N, kerns, lams)
    M = M_from_A(A, lams, N)
    n = len(b)
    def f(y): return 0.25 * y @ M @ y - b @ y
    def g(y): return 0.5 * M @ y - b
    res = minimize(f, np.ones(n), jac=g, method='L-BFGS-B', bounds=[(0.0, None)] * n,
                   options=dict(maxiter=50000, ftol=1e-20, gtol=1e-16, maxcor=60))
    return np.maximum(res.x, 0.0)


def solve_exact(Mat, rhs):
    n = len(Mat)
    if n == 0:
        return []
    MM = [list(row) + [rhs[i]] for i, row in enumerate(Mat)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if MM[r][col] != 0:
                piv = r; break
        if piv is None:
            return None
        MM[col], MM[piv] = MM[piv], MM[col]
        pv = MM[col][col]
        MM[col] = [x / pv for x in MM[col]]
        for r in range(n):
            if r != col and MM[r][col] != 0:
                f = MM[r][col]
                MM[r] = [a - f * c for a, c in zip(MM[r], MM[col])]
    return [MM[i][n] for i in range(n)]


def w_from_y(m, N, kerns, y):
    w = []
    for r in range(len(kerns)):
        wr = []
        for j in range(N):
            s = Fr(0)
            for q in range(N + 1):
                yq = y[q]
                if yq != 0:
                    s += yq * _p(kerns[r], j - q)
            wr.append(s / 2)
        w.append(wr)
    return w


def Aw_exact(A, w, N):
    R = len(w)
    flat = []
    for r in range(R):
        for j in range(N):
            flat.append(w[r][j])
    return [sum(A[q][i] * flat[i] for i in range(len(flat))) for q in range(len(A))]


def exact_S(m, N, kerns, lams, ystart=None, verbose=False, maxit=800):
    A, b, cols = matrices_exact(m, N, kerns, lams)
    if ystart is None:
        ystart = dual_float(m, N, kerns, lams)
    act = sorted(int(q) for q in range(N + 1) if ystart[q] > 1e-12)
    # precompute A[q][col]/lam  columns for the Gram matrix
    for it in range(maxit):
        sub = []
        for q in act:
            row = []
            for qp in act:
                s = Fr(0)
                for i, (r, j) in enumerate(cols):
                    s += A[q][i] * A[qp][i] / lams[r]
                row.append(s / 2)
            sub.append(row)
        sol = solve_exact(sub, [b[q] for q in act]) if act else []
        if sol is None:
            if not act:
                return None, None
            drops = sorted(act, key=lambda q: abs(float(ystart[q])))
            act = [q for q in act if q != drops[0]]
            continue
        y = [Fr(0)] * (N + 1)
        for k, q in enumerate(act):
            y[q] = sol[k]
        neg = [q for q in act if y[q] < 0]
        w = w_from_y(m, N, kerns, y)
        Aw = Aw_exact(A, w, N)
        slack = [Aw[q] - b[q] for q in range(N + 1)]
        bad = [q for q in range(N + 1) if slack[q] < 0]
        if not neg and not bad:
            if any(slack[q] != 0 for q in act):
                if verbose: print("CS fail", [str(slack[q]) for q in act])
                return None, None
            Sp = sum(lams[r] * sum(x * x for x in w[r]) for r in range(len(kerns)))
            by2 = sum(b[q] * y[q] for q in range(N + 1)) / 2
            if Sp != by2:
                if verbose: print("dual/primal mismatch", float(Sp), float(by2))
                return None, None
            return Sp, y
        if neg:
            q = min(neg, key=lambda q: y[q])
            act = [a for a in act if a != q]
        else:
            q = min(bad, key=lambda q: slack[q])
            act = sorted(set(act) | {q})
    if verbose: print("no convergence after", maxit)
    return None, None


def Pval(kerns, lams):
    return sum(lams[r] * sum(x * x for x in kerns[r]) for r in range(len(lams)))


def ab_exact(m, N, kerns, lams, ystart=None, verbose=False):
    S, y = exact_S(m, N, kerns, lams, ystart=ystart, verbose=verbose)
    if S is None:
        return None, None, None
    P = Pval(kerns, lams)
    return P * (m + 2 * S - 2 * N), S, P


def ab_float(m, N, kerns, lams):
    y = dual_float(m, N, kerns, lams)
    kf = [[float(x) for x in k] for k in kerns]
    w = w_from_y(m, N, kf, y)
    S = sum(float(lams[r]) * float(np.dot(w[r], w[r])) for r in range(len(kerns)))
    P = float(Pval(kerns, lams))
    return P * (m + 2 * S - 2 * N), S, P
