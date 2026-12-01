# SCRIPT: EYE_LEDGER
# Eye 1: the exact Erdos-Turan ledger, split by WHERE the slack sits.
#   E = k^2 - N  =  ET(u) - EDGE(u) - LAG(u) - INT(u)       (exact identity, every u)
#   ET(u)   = (u-1)^2/u - N/u + k*T/u                      the Erdos-Turan / Lindstrom bound on E
#   EDGE(u) = T * V_edge / u^2   variance of the 2(u-1) windows that stick out past an end (outer wall)
#   LAG(u)  = 2 T * Delta(u) / u^2, Delta(u) = sum_{d<u} (u-d)(1-r(d))   unused short lags
#   INT(u)  = T * V_int / u^2    variance of the N-u+1 windows fully inside (the interior bubble walls)
# (V_edge, V_int measured about the global mean a_bar = k u / T, so V_edge + V_int = V exactly.)
# Also: F_int = interior variance / interior mean (Fano factor of the interior window counts),
#       baseline F_hyp = (1-u/N)(N-k)/(N-1) for a uniformly random k-subset (hypergeometric).
import sys, json, math
import numpy as np
from fractions import Fraction
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import *


def lag_usage(A, umax):
    A = np.asarray(A, dtype=np.int64)
    r = np.zeros(umax + 1, dtype=np.int64)
    for i in range(len(A) - 1):
        j = np.searchsorted(A, A[i] + umax, side="left")
        d = A[i + 1:j] - A[i]
        r[d] += 1
    return r


def window_counts(A, N, u):
    ind = np.zeros(N, dtype=np.int64)
    ind[np.asarray(A)] = 1
    C = np.concatenate([[0], np.cumsum(ind)])
    t = np.arange(-(u - 1), N)
    hi = np.minimum(t + u, N)
    lo = np.maximum(t, 0)
    return t, C[hi] - C[lo]


def ledger(A, u, r=None):
    A = sorted(A)
    N = A[-1] + 1
    k = len(A)
    T = N + u - 1
    t, a = window_counts(A, N, u)
    if r is None or len(r) < u + 1:
        r = lag_usage(A, u)
    d = np.arange(1, u)
    Delta = int(np.sum((u - d) * (1 - r[1:u])))
    assert np.all(r[1:u] <= 1)
    S1 = int(a.sum()); S2 = int((a * a).sum())
    assert S1 == k * u
    P = int(np.sum((u - d) * r[1:u]))
    assert S2 == k * u + 2 * P  # the Erdos-Turan pair identity, checked exactly
    abar = Fraction(k * u, T)
    interior = (t >= 0) & (t + u <= N)
    ai, ae = a[interior], a[~interior]
    # exact rational variances about the global mean
    def V(x):
        s1 = int(x.sum()); s2 = int((x * x).sum()); n = len(x)
        return Fraction(s2) - 2 * abar * s1 + n * abar * abar
    Vi, Ve = V(ai), V(ae)
    ET = Fraction((u - 1) ** 2, u) - Fraction(N, u) + Fraction(k * T, u)
    EDGE = T * Ve / (u * u)
    LAG = Fraction(2 * T * Delta, u * u)
    INT = T * Vi / (u * u)
    E = k * k - N
    assert ET - EDGE - LAG - INT == E, "ledger identity failed"
    mi = ai.mean(); Fint = ai.var() / mi if mi > 0 else float("nan")
    Fhyp = (1 - u / N) * (N - k) / (N - 1)
    # predicted interior defect if edge+lag cancel the +u term (derived heuristic, section 3)
    pred = (E - k + N / u) * u / (k * N)
    return dict(k=k, N=N, u=u, E=E, c=(k - math.sqrt(N)) / N ** 0.25, ET=float(ET), EDGE=float(EDGE),
                LAG=float(LAG), INT=float(INT), edge_plus_lag_over_u=float((EDGE + LAG) / u),
                F_int=float(Fint), F_hyp=Fhyp, defect=1 - float(Fint), pred_defect=pred,
                defect_over_u_over_N=(1 - float(Fint)) / (u / N))


def ugrid(k, N):
    g = {"sqrtN": int(round(math.sqrt(N)))}
    for x in (0.25, 0.5, 1, 2, 4):
        g["%gN^3/4" % x] = int(round(x * N ** 0.75))
    g["u*=sqrt(kN)"] = int(round(math.sqrt(k * N)))
    return {kk: v for kk, v in g.items() if 2 <= v <= N - 1}


def datasets(maxk_records=4000, singer_q=(31, 61, 101, 151, 199), bose_q=(31, 61, 101), welch_p=(31, 61, 101), seed=1):
    rng = np.random.default_rng(seed)
    D = []
    for k, A in exact_optima().items():
        D.append(("optimal", k, A))
    for k, L, A in load_records():
        if 29 <= k <= maxk_records:
            D.append(("record", k, A))
    for q in singer_q:
        S, v = singer(q)
        D.append(("singer_cut", q + 1, best_cut(S, v)))
        # one typical dilate (lambda=2 if coprime) for contrast
        lam = 2 if math.gcd(2, v) == 1 else 3
        D.append(("singer_dil%d" % lam, q + 1, best_cut(dilate(S, v, lam), v)))
    for q in bose_q:
        B, m = bose(q)
        D.append(("bose_cut", q, best_cut(B, m)))
    for p in welch_p:
        A = welch_costas_sidon(p)
        D.append(("welch_costas", p - 1, A))
    for (k, N) in ((30, 900), (100, 10000), (300, 90000)):
        D.append(("random_k_subset", k, random_subset(N, k, rng)))
    return D


if __name__ == "__main__":
    out = []
    for name, k, A in datasets():
        assert name == "random_k_subset" or is_sidon(A), name
        N = A[-1] + 1
        umax = max(ugrid(k, N).values())
        r = lag_usage(A, umax) if name != "random_k_subset" else None
        for lab, u in ugrid(k, N).items():
            if name == "random_k_subset":
                # not Sidon: the r(d)<=1 assertion does not apply; report variances only
                t, a = window_counts(A, N, u)
                interior = (t >= 0) & (t + u <= N)
                ai = a[interior]
                out.append(dict(set=name, k=k, N=N, u=u, ulab=lab, F_int=float(ai.var() / ai.mean()),
                                F_hyp=(1 - u / N) * (N - k) / (N - 1)))
                continue
            row = ledger(A, u, r)
            row.update(set=name, ulab=lab)
            out.append(row)
    json.dump(out, open("/home/claude/bb/true_r1/eye_ledger_out.json", "w"), indent=0)
    print("rows", len(out))
