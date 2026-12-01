# SCRIPT: R2_LIB
# Shared library for the TRUE-side round-2 build (Erdos 30): data loaders, nulls, the two-wall ledger, the window
# series (counts, left/right wall weights, the two books), and the feedback walk recursion (event-driven, exact algebra).
# Read-only use of the record file, the breaker folder (enumerated rulers) and the false_r1 folder (4,091-mark ruler).
import sys, math, json
from fractions import Fraction as Fr
from math import comb
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import load_records, sidon, singer2, bose2, cut_at, gaps, lag_mult, counts, ledger_float, ledger_exact

RULER21 = [0, 2, 24, 56, 77, 82, 83, 95, 129, 144, 179, 186, 195, 255, 265, 285, 293, 296, 310, 329, 333]
HOMO_R = [0, 2, 7, 18, 22, 31]
HOMO_S = [0, 2, 15, 20, 24, 31]
BIG = "/home/claude/bb/false_r1/ruler_q4096_m6.txt"


def mirror(A):
    L = A[-1]
    return sorted(L - x for x in A)


def load_big():
    A = sorted(int(x) for x in open(BIG).read().split())
    return [x - A[0] for x in A]


def datasets(include_records=True, record_stride=1, singer_dilates=12, seed=1):
    """name, kind, marks. kinds: optimal, record, big, singer, bose."""
    rec = load_records()
    D = []
    for k in range(2, 29):
        if k == 21:
            A = RULER21
        elif k in rec:
            A = rec[k]
        else:
            continue
        if k >= 6:
            D.append(("opt%d" % k, "optimal", A))
    if include_records:
        ks = sorted(k for k in rec if k >= 29)
        for i, k in enumerate(ks):
            if i % record_stride == 0 or k in (606, 833, 1312, 1601, 2046, 3792):
                D.append(("rec%d" % k, "record", rec[k]))
        D.append(("big4091", "big", load_big()))
    rng = np.random.default_rng(seed)
    for p in (31, 61, 101):
        S, v = singer2(p)
        units = [l for l in range(2, v) if math.gcd(l, v) == 1]
        for lam in [1] + rng.choice(units, singer_dilates - 1, replace=False).tolist():
            Dl = sorted(lam * x % v for x in S)
            D.append(("singer%d_x%d" % (p, lam), "singer", cut_at(Dl, v, int(np.argmax(gaps(Dl, v))))))
    for p in (31, 61, 101):
        B, m = bose2(p)
        units = [l for l in range(2, m) if math.gcd(l, m) == 1]
        for lam in [1] + rng.choice(units, 3, replace=False).tolist():
            Dl = sorted(lam * x % m for x in B)
            D.append(("bose%d_x%d" % (p, lam), "bose", cut_at(Dl, m, int(np.argmax(gaps(Dl, m))))))
    return D


def random_matched(A, rng):
    """uniformly random k-subset of [0, N-1] with both endpoints kept (NOT Sidon): the matched-size null"""
    k = len(A); N = A[-1] + 1
    mid = rng.choice(np.arange(1, N - 1), k - 2, replace=False)
    return sorted([0, N - 1] + mid.tolist())


def shortest_window(S, v, kp):
    """shortest window holding kp consecutive marks of the cyclic set S mod v (the selection that makes record rulers)"""
    S = sorted(S); n = len(S)
    D2 = np.array(S + [x + v for x in S])
    sp = D2[kp - 1:kp - 1 + n] - D2[:n]
    i0 = int(np.argmin(sp))
    return (D2[i0:i0 + kp] - D2[i0]).tolist(), i0


def random_window(S, v, kp, rng):
    S = sorted(S); n = len(S)
    D2 = np.array(S + [x + v for x in S]); i = int(rng.integers(0, n))
    return (D2[i:i + kp] - D2[i]).tolist()


# ---------------- two-wall ledger ----------------
def two_wall(A, u):
    """EDGE split into the left wall and the right wall (exact rationals). Returns EDGE_L, EDGE_R plus the full ledger."""
    A = sorted(A); k = len(A); N = A[-1] + 1; T = N + u - 1
    t, a = counts(A, N, u)
    abar = Fr(k * u, T)
    left = t < 0; right = (t + u > N) & (t >= 0)
    def V(x):
        s1 = int(x.sum()); s2 = int((x * x).sum())
        return Fr(s2) - 2 * abar * s1 + len(x) * abar * abar
    L = ledger_exact(A, u)
    EL = T * V(a[left]) / (u * u); ER = T * V(a[right]) / (u * u)
    L.update(EDGE_L=EL, EDGE_R=ER)
    return L


def lindstrom(n):
    """Lindstrom's bound: a Sidon set inside n consecutive integers has fewer than n^(1/2) + n^(1/4) + 1 elements"""
    return math.sqrt(n) + n ** 0.25 + 1


_G = None
def max_sidon(n):
    """largest Sidon set inside n consecutive integers: exact from the optimal ruler lengths G(k) (k <= 28, so n <= 586),
    Lindstrom's bound above that (and never more than n)"""
    global _G
    if _G is None:
        rec = load_records(); _G = {k: rec[k][-1] for k in rec if k <= 28}; _G[21] = 333; _G[1] = 0
    if n <= 586:
        return max(k for k, L in _G.items() if L <= n - 1)
    return min(n, lindstrom(n))


def sidon_end_bound(k, N, u):
    """Derived lower bound on EDGE_L (and EDGE_R) for ANY Sidon set: the left edge window ending at j holds the marks
    in [0, j], a Sidon set in j+1 integers, so its count is < lindstrom(j+1). (T/u^2) sum_j (abar - lindstrom(j+1))_+^2."""
    T = N + u - 1; abar = k * u / T
    j = np.arange(0, u - 1)
    lam = np.array([max_sidon(int(x) + 1) for x in j[:600]] + [lindstrom(int(x) + 1) for x in j[600:]], dtype=float)
    return T / u ** 2 * float((np.maximum(abar - lam, 0) ** 2).sum())


# ---------------- triple formula for the signed flow ----------------
def triple_sums(A, u, s):
    """sum_t a_t WR(t) and sum_t a_t WL(t) by the triple formula (exact integers):
    right: sum over marks z and pairs x<y with y-x<s of ( min(u - |x-z|, y - max(x,z)) )_+
    left : sum over marks z and pairs y<x with x-y<s of ( min(u - |x-z|, min(x,z) - y) )_+"""
    A = sorted(A); R = 0; L = 0
    for i, x in enumerate(A):
        for y in A:
            if y == x or abs(y - x) >= s:
                continue
            for z in A:
                if y > x:
                    M = max(x, z); c = min(u - abs(x - z), y - M)
                    if c > 0:
                        R += c
                else:
                    m = min(x, z); c = min(u - abs(x - z), m - y)
                    if c > 0:
                        L += c
    return R, L


# ---------------- window series ----------------
def window_series(A, u, s, ts, books=False):
    """for window starts ts: count a_t, WL, WR (pairs inside-outside within reach s on each side) and, if books,
    the two books of the directed wall operator K = Pi D (1-Pi) + (1-Pi) D Pi on the local marks."""
    A = np.asarray(sorted(A), dtype=np.int64); n = len(A)
    out = np.zeros((len(ts), 5))
    for r, t in enumerate(ts):
        lo, hi = int(t), int(t) + u - 1
        iL = np.searchsorted(A, lo, "left"); iR = np.searchsorted(A, hi, "right")
        ins = A[iL:iR]; a = len(ins)
        # WR: for x inside, marks y in (hi, x+s-1];  WL: marks y in [x-s+1, lo-1]
        WR = int((np.searchsorted(A, ins + s - 1, "right") - iR).clip(min=0).sum()) if a else 0
        WL = int((iL - np.searchsorted(A, ins - s + 1, "left")).clip(min=0).sum()) if a else 0
        Em = Ep = 0.0
        if books and a:
            jL = np.searchsorted(A, lo - s + 1, "left"); jR = np.searchsorted(A, hi + s - 1, "right")
            loc = A[jL:jR]
            inm = ((loc >= lo) & (loc <= hi)).astype(float)
            dd = loc[None, :] - loc[:, None]
            Dm = ((dd > 0) & (dd < s)).astype(float)
            K = (inm[:, None] * Dm) * (1 - inm)[None, :] + ((1 - inm)[:, None] * Dm) * inm[None, :]
            C = K @ K.T - K.T @ K; Q = K @ K - K.T @ K.T
            Em = float((C * C).sum()) / 8; Ep = float((Q * Q).sum()) / 8
        out[r] = (a, WL, WR, Em, Ep)
    return out


def sample_ts(N, u, nmax=2000):
    stride = max(1, (N + u - 1) // nmax)
    return np.arange(-(u - 1), N, stride)


def rho2(x, y):
    if np.std(x) == 0 or np.std(y) == 0:
        return float("nan")
    return float(np.corrcoef(x, y)[0, 1] ** 2)


# ---------------- feedback: the exact linear walk recursion ----------------
def feedback(A, u, s, D, beta=None, sample=None, exact=False):
    """Back-reaction state, graded by walk depth l = 0..D:
         w^(l)_{t+1} = P_{t+1}( w^(l)_t + beta * H w^(l-1)_t ),   entering mark gets w^(0) = 1.
       H = symmetric reach-s kernel on all marks (H_xy = 1 when 0 < |x-y| < s).  w^(l)_t(x) = beta^l times the number of
       time-ordered walks of l steps that end at x and stayed inside the moving window. Readouts per window:
         R^(l)(t) = sum_{x inside} w^(l)(x) * #(marks beyond the RIGHT wall within reach of x)   (push)
         L^(l)(t) = same with the LEFT wall                                                       (pull)
       Event-driven: between membership changes the update is (I + beta H_II)^n, summed in closed form with
       sum_{n<m} C(n, r) = C(m, r+1). Returns per-depth sums of R and L over all windows, and (optionally) the series at
       the sample times. exact=True uses Fractions (small sets only)."""
    A = sorted(int(x) for x in A); N = A[-1] + 1; Aset = A
    if beta is None:
        beta = Fr(1, u) if exact else 1.0 / u
    Aarr = np.array(A, dtype=np.int64)
    zero = Fr(0) if exact else 0.0

    def inside(t):
        i = int(np.searchsorted(Aarr, t, "left")); j = int(np.searchsorted(Aarr, t + u - 1, "right"))
        return A[i:j], i, j

    def readvec(ins, t, side):
        res = []
        for x in ins:
            if side == "R":
                res.append(int(np.searchsorted(Aarr, x + s - 1, "right")) - int(np.searchsorted(Aarr, t + u - 1, "right")))
            else:
                res.append(int(np.searchsorted(Aarr, t, "left")) - int(np.searchsorted(Aarr, x - s + 1, "left")))
        return [max(0, r) for r in res]

    def Hmat(ins):
        n = len(ins)
        return [[1 if 0 < abs(ins[i] - ins[j]) < s else 0 for j in range(n)] for i in range(n)]

    def matvec(H, v):
        return [sum(H[i][j] * v[j] for j in range(len(v)) if H[i][j]) for i in range(len(v))]

    use_np = not exact
    t = -(u - 1)
    ins, _, _ = inside(t)
    W = [[(Fr(1) if exact else 1.0) for _ in ins]] + [[zero for _ in ins] for _ in range(D)]
    sumR = [zero] * (D + 1); sumL = [zero] * (D + 1)
    series = {}
    samp = set(int(x) for x in sample) if sample is not None else set()
    samp_sorted = sorted(samp)

    def graded_pow(H, W, n, summed):
        # returns graded (I+beta H)^n W  (summed=False) or sum_{q<n} (I+beta H)^q W (summed=True)
        Dp = len(W) - 1
        HP = []  # HP[j][i] = H^i W[j]
        for j in range(Dp + 1):
            row = [W[j]]
            for i in range(1, Dp - j + 1):
                row.append(matvec(H, row[-1]) if not use_np else (H @ row[-1]))
            HP.append(row)
        out = []
        for l in range(Dp + 1):
            acc = None
            for j in range(l + 1):
                i = l - j
                c = comb(n, i + 1) if summed else comb(n, i)
                if c == 0:
                    continue
                coef = (beta ** i) * c
                vec = HP[j][i]
                term = [coef * x for x in vec] if not use_np else coef * vec
                acc = term if acc is None else ([p + q for p, q in zip(acc, term)] if not use_np else acc + term)
            if acc is None:
                acc = [zero] * len(W[0]) if not use_np else np.zeros(len(W[0]))
            out.append(acc)
        return out

    if use_np:
        W = [np.array(w, dtype=float) for w in W]
    while True:
        # next transition time te: window te is the last with the current membership
        nxt_leave = ins[0] if ins else None          # mark x leaves after window t = x
        jR = int(np.searchsorted(Aarr, t + u - 1, "right"))
        nxt_enter = A[jR] - u if jR < len(A) else None  # mark y enters at window y-u+1, so last quiet window is y-u
        cands = [c for c in (nxt_leave, nxt_enter) if c is not None]
        te = min(cands) if cands else N - 1
        te = min(te, N - 1)
        m = te - t + 1  # windows t..te share membership
        if ins:
            if exact:
                H = Hmat(ins)
            else:
                ia = np.array(ins, dtype=np.int64); dd = np.abs(ia[:, None] - ia[None, :])
                H = ((dd > 0) & (dd < s)).astype(float)
            rR = readvec(ins, t, "R"); rL = readvec(ins, t, "L")
            if not exact:
                rR = np.array(rR, dtype=float); rL = np.array(rL, dtype=float)
            S = graded_pow(H, W, m, True)
            for l in range(D + 1):
                vR = sum(a * b for a, b in zip(rR, S[l])); vL = sum(a * b for a, b in zip(rL, S[l]))
                sumR[l] += vR; sumL[l] += vL
            for ts_ in samp_sorted:
                if t <= ts_ <= te:
                    Wq = graded_pow(H, W, ts_ - t, False)
                    series[ts_] = (len(ins), [float(sum(a * b for a, b in zip(rR, Wq[l]))) for l in range(D + 1)],
                                   [float(sum(a * b for a, b in zip(rL, Wq[l]))) for l in range(D + 1)])
            W = graded_pow(H, W, m - 1, False)  # state at window te
        else:
            for ts_ in samp_sorted:
                if t <= ts_ <= te:
                    series[ts_] = (0, [0.0] * (D + 1), [0.0] * (D + 1))
        if te >= N - 1:
            break
        # transition te -> te+1 directly: w' = P'(w + beta H w^(l-1)), entering marks get w^(0) = 1
        ins2, _, _ = inside(te + 1)
        union = sorted(set(ins) | set(ins2))
        pos = {x: i for i, x in enumerate(union)}
        Wu = []
        for l in range(D + 1):
            v = [zero] * len(union)
            for x, val in zip(ins, W[l]):
                v[pos[x]] = val
            Wu.append(v)
        newW = []
        if exact:
            Hu = Hmat(union)
            for l in range(D + 1):
                v = list(Wu[l])
                if l > 0:
                    hv = matvec(Hu, Wu[l - 1])
                    v = [p + beta * q for p, q in zip(v, hv)]
                newW.append([v[pos[x]] for x in ins2])
        else:
            ua = np.array(union, dtype=np.int64); dd = np.abs(ua[:, None] - ua[None, :])
            Hu = ((dd > 0) & (dd < s)).astype(float)
            Wn = [np.array(w, dtype=float) for w in Wu]
            idx2 = [pos[x] for x in ins2]
            for l in range(D + 1):
                v = Wn[l] + (beta * (Hu @ Wn[l - 1]) if l > 0 else 0.0)
                newW.append([float(v[i]) for i in idx2])
        for x in ins2:
            if x not in ins:
                newW[0][ins2.index(x)] += (Fr(1) if exact else 1.0)
        W = newW if exact else [np.array(w, dtype=float) for w in newW]
        ins = ins2; t = te + 1
    return sumR, sumL, series


def feedback_direct(A, u, s, D, beta):
    """slow per-step reference implementation (Fractions) of the same recursion, for the cross-check"""
    A = sorted(A); N = A[-1] + 1
    w = [dict() for _ in range(D + 1)]
    sumR = [Fr(0)] * (D + 1); sumL = [Fr(0)] * (D + 1)
    prev = set()
    for t in range(-(u - 1), N):
        ins = [x for x in A if t <= x <= t + u - 1]
        if t > -(u - 1):
            nw = [dict() for _ in range(D + 1)]
            for l in range(D + 1):
                for x in ins:
                    val = w[l].get(x, Fr(0))
                    if l > 0:
                        val += beta * sum(w[l - 1].get(y, Fr(0)) for y in w[l - 1] if 0 < abs(y - x) < s)
                    if val:
                        nw[l][x] = val
            w = nw
        for x in ins:
            if x not in prev:
                w[0][x] = w[0].get(x, Fr(0)) + 1
        prev = set(ins)
        for l in range(D + 1):
            sumR[l] += sum(w[l].get(x, Fr(0)) * sum(1 for y in A if y > t + u - 1 and y - x < s) for x in ins)
            sumL[l] += sum(w[l].get(x, Fr(0)) * sum(1 for y in A if y < t and x - y < s) for x in ins)
    return sumR, sumL
