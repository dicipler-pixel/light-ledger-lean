"""Degree ladder m* with exact-only reporting.

mass(m) = max{ sum_n y_n : y >= 0 on {1..k}, sum_n y_n (n)_j = F_j, j = 1..m }.
V(m) = 1 - mass(m).  V is nondecreasing in m, m* = least m with V(m) > 0.

A float LP only proposes the support of the extremal measure; every value that is
reported is re-solved in Fractions and re-checked (exact moments, nonnegativity, exact
mass) -- and the primal certificate P is re-checked too (P(0)=1, P(n)<=0 for every
n = 1..k, E[P] = V exact).  If no candidate support verifies, the degree is reported
UNDETERMINED and the ladder stops there: no silent fallback.
"""
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog


def _fall(n, j):
    r = 1
    for i in range(j):
        r *= (n - i)
    return r


def _solve(M, rhs):
    n = len(M)
    aug = [list(map(Fr, M[i])) + [Fr(rhs[i])] for i in range(n)]
    for c in range(n):
        p = next((r for r in range(c, n) if aug[r][c] != 0), None)
        if p is None:
            return None
        aug[c], aug[p] = aug[p], aug[c]
        pv = aug[c][c]
        aug[c] = [x / pv for x in aug[c]]
        for r in range(n):
            if r != c and aug[r][c] != 0:
                f = aug[r][c]
                aug[r] = [a - f * b for a, b in zip(aug[r], aug[c])]
    return [aug[i][n] for i in range(n)]


def _try_columns(F, k, m, S):
    """exact solution of the m moment equations restricted to columns S (|S| >= m needed);
    returns (y_full, mass) or None."""
    S = sorted(set(S))
    if len(S) < m:
        return None
    # pick m columns giving a nonsingular system, preferring the head of S
    cols = [[Fr(_fall(n, j + 1)) for j in range(m)] for n in S]
    rhs = [Fr(F[j]) for j in range(m)]
    # gaussian elimination on the m x (|S|+1) augmented system
    aug = [[cols[c][r] for c in range(len(S))] + [rhs[r]] for r in range(m)]
    piv = []
    row = 0
    for c in range(len(S)):
        p = next((r for r in range(row, m) if aug[r][c] != 0), None)
        if p is None:
            continue
        aug[row], aug[p] = aug[p], aug[row]
        pv = aug[row][c]
        aug[row] = [x / pv for x in aug[row]]
        for r in range(m):
            if r != row and aug[r][c] != 0:
                f = aug[r][c]
                aug[r] = [a - f * b for a, b in zip(aug[r], aug[row])]
        piv.append(c)
        row += 1
        if row == m:
            break
    for r in range(row, m):
        if any(aug[r][c] != 0 for c in range(len(S))):
            return None
        if aug[r][len(S)] != 0:
            return None
    yS = [Fr(0)] * len(S)
    for i, c in enumerate(piv):
        yS[c] = aug[i][len(S)]
    if any(t < 0 for t in yS):
        return None
    y = [Fr(0)] * k
    for i, n in enumerate(S):
        y[n - 1] = yS[i]
    if any(sum(y[n] * _fall(n + 1, j + 1) for n in range(k)) != Fr(F[j]) for j in range(m)):
        return None
    return y, sum(y)


def _candidate_supports(F, k, m, prev):
    """supports proposed by float LPs (several scalings/tolerances) and by the previous degree"""
    out = []
    if prev:
        out.append(list(prev))
        for drop in range(len(prev)):
            out.append(prev[:drop] + prev[drop + 1:])
    b0 = np.array([float(Fr(F[j])) for j in range(m)])
    A0 = np.array([[float(_fall(n, j + 1)) for n in range(1, k + 1)] for j in range(m)])
    for scal in (None, 'row', 'maxent'):
        if scal is None:
            A, b = A0, b0
        elif scal == 'row':
            sc = np.array([A0[j].max() for j in range(m)])
            A, b = A0 / sc[:, None], b0 / sc
        else:
            sc = np.array([float(max(abs(Fr(F[j])), Fr(1))) for j in range(m)])
            A, b = A0 / sc[:, None], b0 / sc
        try:
            res = linprog(-np.ones(k), A_eq=A, b_eq=b, bounds=(0, None), method='highs')
        except Exception:
            continue
        if res.status != 0 or res.x is None:
            continue
        x = res.x
        for tol in (0, 1e-12, 1e-9, 1e-6, 1e-4):
            S = [n for n in range(k) if x[n] > tol]
            if len(S) >= m:
                out.append(S)
        order = np.argsort(-x)
        out.append([int(i) + 1 for i in order[:m]])
        out.append([int(i) + 1 for i in order[:m + 2]])
    return out




def _exact_from_rows(F, k, m, rows):
    """exact c with P(n_i) = 0 on the given m nodes; verified P(n) <= 0 on 1..k."""
    M = [[Fr(_fall(n, j + 1)) for j in range(m)] for n in rows]
    c = _solve(M, [-Fr(1)] * m)
    if c is None:
        return None
    if max(1 + sum(c[j] * _fall(n, j + 1) for j in range(m)) for n in range(1, k + 1)) > 0:
        return None
    V = 1 + sum(c[j] * Fr(F[j]) for j in range(m))
    return c, V


def _node_candidates(F, k, m, prev):
    """candidate tight node sets for the primal certificate, from the float LP multipliers
    (the multipliers ARE the polynomial coefficients c), from the previous support, and
    from random perturbations of both."""
    import itertools
    cands = []
    if prev:
        S = list(prev)
        if len(S) >= m:
            cands.append(S[:m])
            for drop in range(min(len(S), 4)):
                cands.append([n for i, n in enumerate(S) if i != drop][:m])
        else:
            rest = [n for n in range(1, k + 1) if n not in S]
            rest.sort(key=lambda n: (min(abs(n - s) for s in S), n))
            for extra in itertools.combinations(rest[:8], m - len(S)):
                cands.append(S + list(extra))
    b0 = np.array([float(Fr(F[j])) for j in range(m)])
    A0 = np.array([[float(_fall(n, j + 1)) for n in range(1, k + 1)] for j in range(m)])
    for scal in (None, 'row'):
        if scal is None:
            A, b = A0, b0
        else:
            sc = np.array([A0[j].max() for j in range(m)])
            A, b = A0 / sc[:, None], b0 / sc
        try:
            res = linprog(-np.ones(k), A_eq=A, b_eq=b, bounds=(0, None), method='highs')
        except Exception:
            continue
        if res.status != 0 or res.x is None:
            continue
        u = res.eqlin.marginals
        vals = [1 + sum(u[j] * _fall(n, j + 1) for j in range(m)) for n in range(1, k + 1)]
        order = sorted(range(k), key=lambda i: -vals[i])
        cands.append([i + 1 for i in order[:m]])
        cands.append([i + 1 for i in order[:m - 1]] +
                     [i + 1 for i in range(k) if (i + 1) not in [j + 1 for j in order[:m - 1]]][:1])
        tied = [i + 1 for i in range(k) if abs(vals[i]) < 1e-7]
        if len(tied) >= m:
            cands.append(tied[:m])
    return cands


def primal_cert(F, k, m, prev=None):
    """exactly verified P with P(0)=1, P(n)<=0 on 1..k, E[P] > 0 (a proof that m* <= m)."""
    for rows in _node_candidates(F, k, m, prev):
        rows = sorted(set(rows))
        if len(rows) != m:
            continue
        r = _exact_from_rows(F, k, m, rows)
        if r is not None:
            c, V = r
            if V > 0:
                return dict(coeffs=[str(t) for t in c], EP=str(V), rows=rows, ok=True)
    return None


def mass_exact(F, k, m, prev=None):
    """Decide the SIGN of V(m) = 1 - maxmass(m) with an exact certificate either way.

      V(m) > 0  <=>  some rational P has P(0)=1, P(n)<=0 on 1..k and E[P] > 0   (primal cert)
      V(m) <= 0 <=>  some y >= 0 matches the m moments with total mass >= 1     (weak duality)

    Both are re-checked from scratch in Fractions.  Neither found -> 'undetermined'.
    """
    best = None
    cert = None
    for S in _candidate_supports(F, k, m, prev):
        r = _try_columns(F, k, m, S)
        if r is None:
            continue
        y, mass = r
        if best is None or mass > best[1]:
            best = (y, mass)
        if cert is None:
            c = _dual_poly(F, k, m, y)
            if c is not None and Fr(c['EP']) > 0:
                cert = c
    if cert is None:
        cert = primal_cert(F, k, m, prev if prev else (None if best is None else
                          [n for n in range(k) if best[0][n] != 0]))
    if cert is not None:
        return dict(m=m, status='ok', decision='V>0', mass=None if best is None else best[1],
                    V=Fr(cert['EP']), y=None if best is None else best[0],
                    support=None if best is None else [n for n in range(k) if best[0][n] != 0],
                    cert=cert)
    if best is not None and best[1] >= 1:
        return dict(m=m, status='ok', decision='V<=0', mass=best[1], V=1 - best[1],
                    y=best[0], support=[n for n in range(k) if best[0][n] != 0], cert=None)
    return dict(m=m, status='undetermined', decision=None,
                mass=None if best is None else best[1], V=None, y=None, support=None, cert=None)


def _dual_poly(F, k, m, y):
    """from the verified witness, recover P by solving the dual on the witness support"""
    S = [n for n in range(k) if y[n] != 0]
    if len(S) != m:
        return None
    M = [[Fr(_fall(n + 1, j + 1)) for j in range(m)] for n in S]
    c = _solve(M, [-Fr(1)] * m)
    if c is None:
        return None
    if max(1 + sum(c[j] * _fall(n, j + 1) for j in range(m)) for n in range(1, k + 1)) > 0:
        return None
    EP = 1 + sum(c[j] * Fr(F[j]) for j in range(m))
    return dict(coeffs=[str(t) for t in c], EP=str(EP), ok=True)


def ladder(F, k, mmax, hint=None):
    """Exact degree ladder.  Walks out from the hint in both directions until a decided
    degree is found, then monotonically (V is nondecreasing) to the crossing.

    Report: (m*, cells).  m* = None means UNDETERMINED within the degree cap: no exact
    certificate and no exact witness was found, which is reported, never guessed.
    """
    cells = {}

    def V(m):
        if m not in cells:
            prev = None
            for mm in (m - 1, m + 1, m - 2, m + 2):
                if mm in cells and cells[mm]['support']:
                    prev = cells[mm]['support']
                    break
            cells[m] = mass_exact(F, k, m, prev)
        return cells[m]

    hi = min(mmax, k)
    start = max(1, min(hi, hint if hint else hi))
    order = [start]
    step = 1
    while len(order) < hi:
        for cand in (start - step, start + step):
            if 1 <= cand <= hi and cand not in order:
                order.append(cand)
        step += 1
    anchor = None
    for m in order:
        if V(m)['decision'] is not None:
            anchor = m
            break
    if anchor is None:
        return None, list(cells.values())
    if cells[anchor]['decision'] == 'V>0':
        m = anchor
        while m > 1:
            q = V(m - 1)
            if q['decision'] is None:
                return None, list(cells.values())
            if q['decision'] == 'V>0':
                m -= 1
            else:
                return m, list(cells.values())
        return 1, list(cells.values())
    m = anchor
    while m < hi:
        m += 1
        q = V(m)
        if q['decision'] is None:
            return None, list(cells.values())
        if q['decision'] == 'V>0':
            return m, list(cells.values())
    return None, list(cells.values())
