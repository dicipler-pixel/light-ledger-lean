"""Laurent-polynomial arithmetic in s = 1/t, exact rational, for the
effective-constant proof.  A Laurent polynomial is a dict {exponent: Fraction}.
"""
from fractions import Fraction as F


def lmul(P, Q):
    out = {}
    for e1, c1 in P.items():
        for e2, c2 in Q.items():
            e = e1 + e2
            out[e] = out.get(e, F(0)) + c1 * c2
    return {e: c for e, c in out.items() if c != 0}


def ladd(*Ps):
    out = {}
    for P in Ps:
        for e, c in P.items():
            out[e] = out.get(e, F(0)) + c
    return {e: c for e, c in out.items() if c != 0}


def lscale(P, k):
    return {e: c * k for e, c in P.items() if c * k != 0}


def lneg(P):
    return {e: -c for e, c in P.items()}


def lpow(P, n):
    out = {0: F(1)}
    for _ in range(n):
        out = lmul(out, P)
    return out


def to_poly(P):
    """shift so that the smallest exponent is 0; returns coefficient list
    (ascending powers of s) and the shift."""
    if not P:
        return [F(0)], 0
    e0 = min(P)
    deg = max(P) - e0
    out = [F(0)] * (deg + 1)
    for e, c in P.items():
        out[e - e0] += c
    return out, e0


def poly_mul(A, B):
    out = [F(0)] * (len(A) + len(B) - 1)
    for i, x in enumerate(A):
        if x:
            for j, y in enumerate(B):
                if y:
                    out[i + j] += x * y
    return out


def poly_eval(A, x):
    r = F(0)
    for c in reversed(A):
        r = r * x + c
    return r


def bernstein_nonneg(A, vmax=F(1), maxdeg=60):
    """True if the polynomial A(v) (ascending) is >= 0 on [0, vmax] is *proved*
    by a nonnegative Bernstein representation of some degree <= maxdeg.
    Returns (ok, degree)."""
    # scale v = vmax*u, u in [0,1]
    B = [c * vmax ** i for i, c in enumerate(A)]
    d = len(B) - 1
    from math import comb
    n = d
    while n <= maxdeg:
        ok = True
        for k in range(n + 1):
            s = F(0)
            for i in range(min(k, d) + 1):
                if B[i]:
                    s += B[i] * F(comb(k, i), comb(n, i))
            if s < 0:
                ok = False
                break
        if ok:
            return True, n
        n += 1
    return False, n
