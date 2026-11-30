"""Exact machinery for the floor question.

Convention (validated against the reflected lift):  indices j >= 0,
w_j = 1 + f_j with f_j = 0 for j >= N, energy  sum_{j=0}^{N-1} w_j^2,
coverage  sum_i p_i w_{q+i} >= 1 for q in [0,N].

Dual:   S = N - R_z,   R_z = (1/4) min_{y>=0, y in R^{N+1}} sum_j ((p*y)_j - 2)^2
        ab = P*(m - 2 R_z),  P = sum_r lam_r ||p^r||^2.
"""
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import nnls


def Amat(p, m, N):
    """A[j][q] = p[j-q] for 0<=j-q<m, j in [0,N), q in [0,N]."""
    A = np.zeros((N, N + 1))
    for j in range(N):
        for i in range(m):
            q = j - i
            if 0 <= q <= N:
                A[j, q] += float(p[i])
    return A


def Afr(p, m, N):
    A = [[Fr(0)] * (N + 1) for _ in range(N)]
    for j in range(N):
        for i in range(m):
            q = j - i
            if 0 <= q <= N:
                A[j][q] += Fr(p[i])
    return A


def rz_float(comps, m, L):
    """comps = [(weight, p), ...]; returns R_z (float)."""
    N = L * m
    rows = []
    t = []
    for w, p in comps:
        A = Amat(p, m, N)
        sw = np.sqrt(float(w))
        rows.append(sw * A)
        t.append(sw * 2.0 * np.ones(N))
    B = np.vstack(rows)
    tt = np.concatenate(t)
    sol, res = nnls(B, tt, maxiter=200 * B.shape[1])
    return (res ** 2) / 4.0, sol


def rz_exact(comps, m, L):
    """Exact R_z with KKT verification. comps=[(Fr weight, [Fr kernel]),...]."""
    N = L * m
    n = N + 1
    # G = (1/2) sum w A^T A ; b = sum w A^T 1
    G = [[Fr(0)] * n for _ in range(n)]
    bb = [Fr(0)] * n
    for w, p in comps:
        A = Afr(p, m, N)
        for j in range(N):
            for q1 in range(n):
                a1 = A[j][q1]
                if a1:
                    bb[q1] += w * a1
                    for q2 in range(n):
                        a2 = A[j][q2]
                        if a2:
                            G[q1][q2] += w * a1 * a2 / 2
    # float solve for support guess
    zf, sol = rz_float([(float(w), [float(x) for x in p]) for w, p in comps], m, L)
    supp = [i for i in range(n) if sol[i] > 1e-9]
    # exact active-set solve with fallback enumeration (small supports)
    def solve_supp(S):
        k = len(S)
        M = [[G[i][j] for j in S] + [bb[i]] for i in S]
        # gaussian elimination
        for c in range(k):
            piv = None
            for r in range(c, k):
                if M[r][c] != 0:
                    piv = r
                    break
            if piv is None:
                return None
            M[c], M[piv] = M[piv], M[c]
            pv = M[c][c]
            M[c] = [x / pv for x in M[c]]
            for r in range(k):
                if r != c and M[r][c] != 0:
                    f = M[r][c]
                    M[r] = [M[r][t] - f * M[c][t] for t in range(k + 1)]
        y = [Fr(0)] * n
        for idx, i in enumerate(S):
            y[i] = M[idx][k]
        return y

    def kkt(y):
        if any(v < 0 for v in y):
            return False
        for i in range(n):
            gi = sum(G[i][j] * y[j] for j in range(n)) - bb[i]
            if y[i] == 0 and gi < 0:
                return False
        return True

    y = solve_supp(supp) if supp else [Fr(0)] * n
    if y is not None and kkt(y):
        pass
    else:
        # enumerate subsets of the float support plus neighbours
        found = None
        cand = set(supp)
        import itertools
        order = sorted(cand)
        for r in range(len(order), -1, -1):
            for S in itertools.combinations(order, r):
                y2 = solve_supp(list(S))
                if y2 is not None and kkt(y2):
                    found = y2
                    break
            if found:
                break
        if found is None:
            raise RuntimeError("exact active-set failed")
        y = found
    # R_z = (1/4) sum_r lam_r sum_{j<N} ((A_r y)_j - 2)^2   (lambda-average of residuals)
    val = Fr(0)
    for j in range(N):
        for w, p in comps:
            s = Fr(0)
            for i in range(m):
                q = j - i
                if 0 <= q <= N:
                    s += p[i] * y[q]
            val += w * (s - 2) ** 2
    val = val / 4
    return val, y


def ab_exact(comps, m, L):
    N = L * m
    R = rz_exact(comps, m, L)[0]
    P = sum(w * sum(x * x for x in p) for w, p in comps)
    return P * (m - 2 * R), P, R


def ker(s, t, m):
    """symmetric kernel from the two free parameters (m=5: (s,t,u,t,s); m=6: (s,t,u,u,t,s))."""
    if m == 5:
        u = 1 - 2 * s - 2 * t
        return [s, t, u, t, s]
    if m == 6:
        u = Fr(1, 2) - s - t
        return [s, t, u, u, t, s]
    if m == 4:
        return [s, Fr(1, 2) - s, Fr(1, 2) - s, s]
    raise ValueError
