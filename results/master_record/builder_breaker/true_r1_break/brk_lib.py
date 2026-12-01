# SCRIPT: BRK_LIB
# Breaker's own independent library (round 1, TRUE side, Erdos 30). Written from scratch; does not import the builder's code.
# Ledger of Theorem A computed directly from the definitions, plus set builders (Singer by a different route, Bose, Ruzsa).
import math, itertools
from fractions import Fraction as Fr
import numpy as np

REC = "/home/claude/light-ledger-lean/results/erdos30/G_excess/results/record_witnesses.txt"


def load_records():
    out = {}
    for line in open(REC):
        head, marks = line.split(":")
        A = [int(x) for x in marks.split()]
        out[len(A)] = A
    return out


def sidon(A):
    s = set()
    A = sorted(A)
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            d = A[j] - A[i]
            if d in s:
                return False
            s.add(d)
    return True


def counts(A, N, u):
    """window counts a_t for t = -(u-1) .. N-1 (T = N+u-1 windows), by prefix sums"""
    ind = np.zeros(N + 1, dtype=np.int64)
    np.add.at(ind, np.asarray(A, dtype=np.int64) + 1, 1)
    C = np.cumsum(ind)  # C[x] = #marks < x
    t = np.arange(-(u - 1), N)
    hi = np.minimum(t + u, N); lo = np.maximum(t, 0)
    return t, C[hi] - C[lo]


def lag_mult(A, umax):
    """r(d) = number of ordered pairs x<y with y-x=d, d < umax (any set, multiplicity kept)"""
    A = np.sort(np.asarray(A, dtype=np.int64))
    r = np.zeros(umax + 1, dtype=np.int64)
    for i in range(len(A) - 1):
        j = np.searchsorted(A, A[i] + umax, "left")
        np.add.at(r, A[i + 1:j] - A[i], 1)
    return r


def ledger_exact(A, u):
    """Theorem A pieces in exact rationals. Valid for ANY finite set with min 0 (Delta may go negative if not Sidon)."""
    A = sorted(A); k = len(A); N = A[-1] + 1; T = N + u - 1
    t, a = counts(A, N, u)
    r = lag_mult(A, u)
    Delta = sum((u - d) * (1 - int(r[d])) for d in range(1, u))
    abar = Fr(k * u, T)
    inter = (t >= 0) & (t + u <= N)
    def V(x):
        s1 = int(x.sum()); s2 = int((x * x).sum())
        return Fr(s2) - 2 * abar * s1 + len(x) * abar * abar
    Vi, Ve = V(a[inter]), V(a[~inter])
    BOUND = Fr((u - 1) ** 2, u) - Fr(N, u) + Fr(k * T, u)
    EDGE = T * Ve / (u * u); LAG = Fr(2 * T * Delta, u * u); INT = T * Vi / (u * u)
    return dict(k=k, N=N, u=u, E=k * k - N, BOUND=BOUND, EDGE=EDGE, LAG=LAG, INT=INT)


def ledger_float(A, u, r=None):
    A = sorted(A); k = len(A); N = A[-1] + 1; T = N + u - 1
    t, a = counts(A, N, u)
    if r is None or len(r) < u + 1:
        r = lag_mult(A, u)
    d = np.arange(1, u)
    Delta = float(np.sum((u - d) * (1 - r[1:u])))
    abar = k * u / T
    inter = (t >= 0) & (t + u <= N)
    ai, ae = a[inter].astype(float), a[~inter].astype(float)
    Vi = float(((ai - abar) ** 2).sum()); Ve = float(((ae - abar) ** 2).sum())
    BOUND = (u - 1) ** 2 / u - N / u + k * T / u
    EDGE = T * Ve / u ** 2; LAG = 2 * T * Delta / u ** 2; INT = T * Vi / u ** 2
    E = k * k - N
    sl = BOUND - E
    Fint = ai.var() / ai.mean() if ai.mean() > 0 else float("nan")
    return dict(k=k, N=N, u=u, E=E, BOUND=BOUND, EDGE=EDGE, LAG=LAG, INT=INT, slack=sl,
                edge_sh=EDGE / sl, lag_sh=LAG / sl, int_sh=INT / sl, el_over_u=(EDGE + LAG) / u, F_int=Fint,
                resid=BOUND - EDGE - LAG - INT - E)


def end_mass_ratio(A, m):
    A = sorted(A); k = len(A); L = A[-1]
    B = sum(sum(A[:j]) + sum(L - x for x in A[k - j:]) for j in range(1, m + 1))
    g = L / (k - 1)
    Bu = sum(g * j * (j - 1) for j in range(1, m + 1))
    return B / Bu


# ---------- finite field GF(p^n) for prime p, via a primitive polynomial found by order test ----------
def _factor(n):
    f = []; p = 2
    while p * p <= n:
        if n % p == 0:
            f.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        f.append(n)
    return f


def _mulmod(a, b, mod, p):
    n = len(mod) - 1
    res = [0] * (2 * n)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    res[i + j] = (res[i + j] + x * y) % p
    for d in range(2 * n - 1, n - 1, -1):
        c = res[d]
        if c:
            for j in range(n + 1):
                res[d - n + j] = (res[d - n + j] - c * mod[j]) % p
    return res[:n]


def _pow(base, e, mod, p):
    n = len(mod) - 1
    r = [1] + [0] * (n - 1)
    while e:
        if e & 1:
            r = _mulmod(r, base, mod, p)
        base = _mulmod(base, base, mod, p)
        e >>= 1
    return r


def primitive(p, n, seed=0):
    rng = np.random.default_rng(seed)
    order = p ** n - 1
    fac = _factor(order)
    one = [1] + [0] * (n - 1)
    x = [0, 1] + [0] * (n - 2)
    for _ in range(100000):
        c = [int(v) for v in rng.integers(0, p, n)]
        if c[0] == 0:
            continue
        mod = c + [1]
        if _pow(x, order, mod, p) != one:
            continue
        if all(_pow(x, order // f, mod, p) != one for f in fac):
            return mod
    raise RuntimeError


def singer2(p, seed=3):
    """Singer set by the trace-free / line route: {i : x^i lies in the 2-dim subspace spanned by 1 and x} mod v,
    found with a randomly chosen primitive cubic (different route from the builder's)."""
    mod = primitive(p, 3, seed)
    v = p * p + p + 1
    x = [0, 1, 0]
    e = [1, 0, 0]
    S = []
    for i in range(v):
        if e[2] == 0:
            S.append(i)
        e = _mulmod(e, x, mod, p)
    assert len(S) == p + 1
    return S, v


def bose2(p, seed=5):
    mod = primitive(p, 2, seed)
    m = p * p - 1
    x = [0, 1]; e = [1, 0]; B = []
    for i in range(m):
        if e[1] == 1:
            B.append(i)
        e = _mulmod(e, x, mod, p)
    assert len(B) == p
    return B, m


def ruzsa(p):
    """Ruzsa set mod p(p-1): {p*i + (p-1)*g^i mod p(p-1)}, i = 1..p-1"""
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // f, p) != 1 for f in _factor(p - 1)))
    m = p * (p - 1)
    R = sorted(set((p * i + (p - 1) * pow(g, i, p)) % m for i in range(1, p)))
    assert len(R) == p - 1
    return R, m


def cut_at(S, v, gap_index):
    S = sorted(S)
    start = S[(gap_index + 1) % len(S)]
    return sorted((x - start) % v for x in S)


def gaps(S, v):
    S = sorted(S)
    return [(S[(i + 1) % len(S)] - S[i]) % v for i in range(len(S))]
