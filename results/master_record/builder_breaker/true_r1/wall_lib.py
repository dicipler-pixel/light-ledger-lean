# SCRIPT: WALL_LIB
# Shared data loaders and set builders for the bubble-wall build (Erdos 30, TRUE side, round 1).
# Read-only use of /home/claude/light-ledger-lean. Nothing there is written.
import numpy as np

REC = "/home/claude/light-ledger-lean/results/erdos30/G_excess/results/record_witnesses.txt"

# Known optimal 21-mark ruler (length 333, A003022). It is missing from record_witnesses.txt
# because 21 marks sets no excess record. Verified as Sidon by is_sidon() before use.
RULER21 = [0, 2, 24, 56, 77, 82, 83, 95, 129, 144, 179, 186, 195, 255, 265, 285, 293, 296, 310, 329, 333]
A003022 = {2: 1, 3: 3, 4: 6, 5: 11, 6: 17, 7: 25, 8: 34, 9: 44, 10: 55, 11: 72, 12: 85, 13: 106, 14: 127,
           15: 151, 16: 177, 17: 199, 18: 216, 19: 246, 20: 283, 21: 333, 22: 356, 23: 372, 24: 425,
           25: 480, 26: 492, 27: 553, 28: 585}

HOMO_R = [0, 2, 7, 18, 22, 31]
HOMO_S = [0, 2, 15, 20, 24, 31]


def is_sidon(A):
    A = np.asarray(sorted(A), dtype=np.int64)
    parts = [A[i + 1:] - A[i] for i in range(len(A) - 1)]
    if not parts:
        return True
    d = np.concatenate(parts)
    return len(np.unique(d)) == len(d)


def load_records():
    out = []
    with open(REC) as f:
        for line in f:
            head, marks = line.split(":")
            k, L = map(int, head.split())
            A = [int(x) for x in marks.split()]
            assert len(A) == k and A[0] == 0 and A[-1] == L, (k, L)
            out.append((k, L, A))
    return out


def exact_optima():
    """Optimal Golomb rulers 6..28 marks (lengths checked against A003022)."""
    rec = {k: A for k, L, A in load_records() if k <= 28}
    rec[21] = RULER21
    res = {}
    for k in range(6, 29):
        A = rec[k]
        assert len(A) == k and A[-1] == A003022[k], k
        res[k] = A
    return res


# ---------- finite fields (prime q only) ----------

def _polymulmod(a, b, mod, q):
    # a, b: coefficient lists low->high of length n; mod: monic of degree n (list length n+1)
    n = len(mod) - 1
    prod = [0] * (2 * n - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                prod[i + j] = (prod[i + j] + x * y) % q
    for d in range(2 * n - 2, n - 1, -1):
        c = prod[d]
        if c:
            for j in range(n + 1):
                prod[d - n + j] = (prod[d - n + j] - c * mod[j]) % q
    return prod[:n]


def _primitive_poly(q, n):
    import itertools
    order = q ** n - 1
    fac = _factor(order)
    for coeffs in itertools.product(range(q), repeat=n):
        if coeffs[0] == 0:
            continue
        mod = list(coeffs) + [1]
        # test that x has order exactly q^n-1
        ok = True
        for p in fac:
            if _powx(order // p, mod, q) == [1] + [0] * (n - 1):
                ok = False
                break
        if ok and _powx(order, mod, q) == [1] + [0] * (n - 1):
            return mod
    raise RuntimeError("no primitive polynomial")


def _powx(e, mod, q):
    n = len(mod) - 1
    res = [1] + [0] * (n - 1)
    base = [0, 1] + [0] * (n - 2)
    while e:
        if e & 1:
            res = _polymulmod(res, base, mod, q)
        base = _polymulmod(base, base, mod, q)
        e >>= 1
    return res


def _factor(n):
    f, p = [], 2
    while p * p <= n:
        if n % p == 0:
            f.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        f.append(n)
    return f


def singer(q):
    """Singer perfect difference set mod v=q^2+q+1 (q prime): k=q+1."""
    mod = _primitive_poly(q, 3)
    v = q * q + q + 1
    c0, c1, c2 = mod[0], mod[1], mod[2]
    e = [1, 0, 0]
    S = set()
    for i in range(v):  # x^i with zero x^2 coefficient, i in [0,v) suffices: scalar multiples repeat mod v
        if e[2] == 0:
            S.add(i)
        # multiply by x: (e0 + e1 x + e2 x^2) x = e0 x + e1 x^2 + e2 x^3, x^3 = -(c0 + c1 x + c2 x^2)
        e = [(-e[2] * c0) % q, (e[0] - e[2] * c1) % q, (e[1] - e[2] * c2) % q]
    S = sorted(S)
    assert len(S) == q + 1, (q, len(S))
    return S, v


def bose(q):
    """Bose set mod q^2-1 (q prime): k=q."""
    mod = _primitive_poly(q, 2)
    m = q * q - 1
    c0, c1 = mod[0], mod[1]
    e = [1, 0]
    B = []
    for i in range(m):
        if e[1] == 1:  # alpha^i - alpha in GF(q)  <=> coefficient of alpha equals 1
            B.append(i)
        e = [(-e[1] * c0) % q, (e[0] - e[1] * c1) % q]
    assert len(B) == q, (q, len(B))
    return B, m


def best_cut(S, v):
    """Cyclic set -> linear ruler by cutting at the largest gap. Returns marks starting at 0."""
    S = sorted(S)
    gaps = [(S[(i + 1) % len(S)] - S[i]) % v for i in range(len(S))]
    i = int(np.argmax(gaps))
    start = S[(i + 1) % len(S)]
    A = sorted(((x - start) % v) for x in S)
    return A


def dilate(S, v, lam):
    return sorted((lam * x) % v for x in S)


def welch_costas_sidon(p, M=None):
    """Welch Costas permutation f(i)=g^i mod p (i=0..p-2) lifted to a Sidon set {i*M + f(i)}.
    If M is None, take the smallest M >= p for which the lift is Sidon."""
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // r, p) != 1 for r in _factor(p - 1)))
    f = [pow(g, i, p) for i in range(p - 1)]
    if M is not None:
        A = [i * M + f[i] for i in range(p - 1)]
        return sorted(A)
    for M in range(p, 3 * p):
        A = [i * M + f[i] for i in range(p - 1)]
        if is_sidon(A):
            m0 = min(A)
            return sorted(x - m0 for x in A)
    raise RuntimeError


def random_subset(N, k, rng):
    A = np.sort(rng.choice(N, size=k, replace=False))
    A = A - A[0]
    return A.tolist()
