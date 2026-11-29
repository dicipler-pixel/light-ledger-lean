"""The critical atom: exact max-mass LP with rigorous primal-dual certificates.

For a law of N on {0,...,k} with falling-factorial moments F_j = E[(N)_j] and atom
p0 = Pr(N=0), define

    M_m = max{ sum_n y_n : y >= 0 on {1..k}, sum_n y_n (n)_j = F_j for j = 1..m }

(the max-mass / moment-space problem).  The polynomial certificate value at degree m
is  value_m = 1 - M_m, so degree m certifies iff M_m < 1.

This module computes M_m EXACTLY.  A float LP only proposes a basis; the reported
value carries an exact rational primal-dual pair:

    y   >= 0 on {1..k},   A y = F,        mass(y) = V
    beta rational,        (A^T beta)_n >= 1 for every n = 1..k,   beta.F = V

Weak duality gives mass(z) <= beta.F for every feasible z, so V is the exact optimum.
"""

from fractions import Fraction
import itertools
import numpy as np
from scipy.optimize import linprog


def fall_rows(k, m):
    """A[j-1][n-1] = (n)_j for n = 1..k, j = 1..m  (integers)."""
    return [[fallfact(n, j) for n in range(1, k + 1)] for j in range(1, m + 1)]


def fallfact(n, j):
    out = 1
    for i in range(j):
        out *= n - i
    return out


def _solve_exact(M, rhs):
    """Exact solve of the square system M x = rhs (Fractions).  Returns x or None."""
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] + [Fraction(rhs[i])] for i in range(n)]
    for c in range(n):
        p = None
        for r in range(c, n):
            if A[r][c] != 0:
                p = r
                break
        if p is None:
            return None
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [v / pv for v in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [A[r][j] - f * A[c][j] for j in range(n + 1)]
    return [A[i][n] for i in range(n)]


def _exact_primal(A, F, S):
    """Exact y supported on S (0-based positions) with A y = F; None if inconsistent."""
    m = len(A)
    cols = list(S)
    # Gaussian elimination on the m x |S| system, checking consistency exactly
    M = [[Fraction(A[i][c]) for c in cols] + [Fraction(F[i])] for i in range(m)]
    rows = len(M)
    ncol = len(cols)
    piv = []
    r = 0
    for c in range(ncol):
        p = None
        for rr in range(r, rows):
            if M[rr][c] != 0:
                p = rr
                break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [v / pv for v in M[r]]
        for rr in range(rows):
            if rr != r and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [M[rr][j] - f * M[r][j] for j in range(ncol + 1)]
        piv.append(c)
        r += 1
        if r == rows:
            break
    for rr in range(r, rows):
        if M[rr][ncol] != 0:
            return None                      # inconsistent
    x = [Fraction(0)] * ncol
    for i, c in enumerate(piv):
        x[c] = M[i][ncol]
    return x


def _exact_dual(A, F, T):
    """Exact beta with (A^T beta)_n = 1 on T (0-based n-1); None if singular."""
    m = len(A)
    M = [[Fraction(A[j][n]) for j in range(m)] for n in T]
    if len(M) != m:
        return None
    b = [Fraction(1)] * m
    return _solve_exact(M, b)


def balanced_rows(k, m):
    """p_i(n) = (n/k) u^(i-1),  u = (2n-(k+1))/k,  i = 1..m,  n = 1..k.

    span{p_1..p_m} = {polynomials of degree <= m with p(0) = 0}, the same space as
    span{(x)_1..(x)_m}, so the LP is unchanged -- but now |p_i(n)| <= 1, which is what
    the falling-factorial matrix fails to be: there (n)_j/scale_j ~ (lambda/k)^j is
    ~1e-10 for the top rows and the simplex loses the basis."""
    return [[(Fraction(n, k) * (Fraction(2 * n - (k + 1), k)) ** (i - 1))
             for n in range(1, k + 1)] for i in range(1, m + 1)]


def mass_lp(prob, k, m, extra=4, verbose=False):
    """Exact M_m for the law prob (prob[n-1] = P(N=n), n = 1..k).

    The balanced float LP only proposes the optimal basis; the value is then certified
    exactly in the falling-factorial basis by a rational primal-dual pair:
        beta with (A^T beta)_n >= 1 for all n = 1..k   (so mass <= beta.F), and
        y >= 0 supported on T with A y = F and mass(y) = beta.F.
    """
    A = fall_rows(k, m)
    Fv = [sum(prob[n] * A[j][n] for n in range(k)) for j in range(m)]
    if m == 1:
        assert Fv[0] == sum(prob[n] * (n + 1) for n in range(k))
    P = balanced_rows(k, m)
    Pf = np.array([[float(P[i][n]) for n in range(k)] for i in range(m)])
    Mf = np.array([float(sum(prob[n] * P[i][n] for n in range(k))) for i in range(m)])
    res = linprog(-np.ones(k), A_eq=Pf, b_eq=Mf, bounds=[(0, None)] * k, method="highs")
    res2 = linprog(Mf, A_ub=-Pf.T, b_ub=-np.ones(k), bounds=[(None, None)] * m, method="highs")
    if not res.success or not res2.success:
        return {"m": m, "value": None, "exact": False, "why": "float failure"}
    yf = np.clip(res.x, 0, None)
    act = np.abs(Pf.T @ res2.x - 1.0)
    order = list(np.argsort(act))
    pool = [n for n in order if act[n] < 1e-6 or yf[n] > 1e-9]
    for n in order[:m + extra]:
        if n not in pool:
            pool.append(n)
    pool = pool[:min(len(pool), m + extra)]
    for T in itertools.islice(itertools.combinations(sorted(pool), m), 20000):
        b = _exact_dual(A, Fv, list(T))
        if b is None:
            continue
        if not all(sum(b[j] * A[j][n] for j in range(m)) >= 1 for n in range(k)):
            continue
        yT = _exact_primal(A, Fv, list(T))
        if yT is None or any(v < 0 for v in yT):
            continue
        val = sum(b[j] * Fv[j] for j in range(m))
        if sum(yT) != val:
            continue
        return {"m": m, "value": val, "beta": b, "y": yT, "support": list(T), "exact": True}
    # deterministic fallback: the observed extremal supports are subsets of
    # {1,...,m+2} union {k}; search those exhaustively (a few thousand subsets).
    base = sorted(set(list(range(1, min(m + 2, k) + 1)) + [k]))
    for T in itertools.combinations(base, m):
        b = _exact_dual(A, Fv, list(T))
        if b is None:
            continue
        if not all(sum(b[j] * A[j][n] for j in range(m)) >= 1 for n in range(k)):
            continue
        yT = _exact_primal(A, Fv, list(T))
        if yT is None or any(v < 0 for v in yT):
            continue
        val = sum(b[j] * Fv[j] for j in range(m))
        if sum(yT) != val:
            continue
        return {"m": m, "value": val, "beta": b, "y": yT, "support": list(T), "exact": True}
    return {"m": m, "value": None, "exact": False, "why": "basis not certified",
            "float_primal": -res.fun, "float_dual": float(res2.fun), "pool": pool}


def crit_atom(M, p0):
    """p0^crit(m) = 1 - 1/Mtil = 1 - (1-p0)/M  (M = raw max mass)."""
    return 1 - (1 - p0) / M


def certify_value(M):
    return 1 - M


def mass_lp_bruteforce(prob, k, m):
    """Exact M_m by brute force over ALL m-subsets of {1..k} (small k only).

    Every basic feasible solution of the dual sits on m active constraints, so
        M_m = max over m-subsets T with A_T^T nonsingular and beta >= 1 everywhere
              of beta.F.
    Rigorous, LP-solver-free, and independent of mass_lp.
    """
    A = fall_rows(k, m)
    Fv = [sum(prob[n] * A[j][n] for n in range(k)) for j in range(m)]
    best = None
    bestT = None
    for T in itertools.combinations(range(k), m):
        b = _exact_dual(A, Fv, list(T))
        if b is None:
            continue
        if not all(sum(b[j] * A[j][n] for j in range(m)) >= 1 for n in range(k)):
            continue
        v = sum(b[j] * Fv[j] for j in range(m))
        if best is None or v < best:
            best = v
            bestT = T
    return {"m": m, "value": best, "support": bestT, "exact": best is not None}
