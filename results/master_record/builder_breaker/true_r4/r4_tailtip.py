# SCRIPT: R4_TAILTIP
# (3) The short-lag lemma through long differences: Lemma T ("the tail controls the tip").
# Statement (derived in BUILD_TRUE_R4 section 3). Sidon set, k marks, length L, window u. Let X = the lags d < u that no pair
# uses, x = |X|, Delta(u) = sum_{d in X} (u - d). For every rank m with M_m = m k - m(m+1)/2 >= u:
#     x (M_m - u) + x (x+1)/2 + Delta(u)  <=  H_m  =  budget_m - B_m,
#     budget_m = L m(m+1)/2 - M_m(M_m+1)/2,   B_m = sum_{j<=m} (end mass of the first and last j marks)   (1941 ledger),
# because the M_m spans of rank <= m are distinct positive integers that avoid X. Provable from (k, L) alone with
# B_m >= Bfloor_m = sum_{j<=m} 2 sum_{i<=j} G(i)  (a_i >= G(i), the optimal length for i marks; exact to 28 marks, then
# the Rokicki-Dogon-quoted lower bound i^2 - 2 i^1.5 + sqrt(i) - 2).
# Checks (each can fail):
#  (A) the measured inequality on every ruler in the data (optima, records, enumerated 6..11, Singer images): 0 violations;
#  (B) the (k, L)-only bound on LAG(ceil sqrt N)/N against Lemma S1's bound and against the measured maxima per c bin;
#  (C) the tight fake sets of the round-3 break (distinct gaps, windows <= 2 marks, LAG/N -> 3/4) must be REJECTED by
#      Lemma T: either the inequality fails for them (they are not Sidon), or their (k, L) gives a smaller bound.
#  (D) asymptotics: fraction of lags below sqrt N left unused <= (1 - c^2)/2 + o(1); LAG/N <= 2t - t^2, t = (1 - c^2)/2.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r4")
from r4_lib import *
sys.path.insert(0, "/home/claude/bb/true_r3")
from r3_shortlag import Zmin

rec = load_records()
GEX = {k: rec[k][-1] for k in rec if k <= 28}; GEX[21] = 333; GEX[1] = 0


def Gfloor(i):
    if i in GEX:
        return GEX[i]
    return max(0.0, i * i - 2 * i ** 1.5 + math.sqrt(i) - 2)


def measured_terms(A, u):
    A = np.asarray(sorted(A)); k = len(A); L = int(A[-1])
    r = lag_mult(A.tolist(), u)
    X = [d for d in range(1, u) if r[d] == 0]
    x = len(X); Dl = sum(u - d for d in X)
    out = []
    for m in range(1, k):
        M = m * k - m * (m + 1) // 2
        if M < u:
            continue
        Sig = sum(int((A[j:] - A[:-j]).sum()) for j in range(1, m + 1))
        H = Sig - M * (M + 1) // 2
        out.append((m, M, H, x * (M - u) + x * (x + 1) // 2 + Dl))
        if m > 60:
            break
    return x, Dl, out


def bound_kL(k, L, u):
    """largest Delta(u) allowed by Lemma T for ANY Sidon set with k marks and length L; None if no x is feasible"""
    best = None
    bf = 0.0; cum = 0.0
    for m in range(1, k):
        cum += 2 * Gfloor(m) if m >= 1 else 0
        bf += cum
        M = m * k - m * (m + 1) // 2
        if M < u:
            continue
        R = L * m * (m + 1) / 2 - M * (M + 1) / 2 - bf
        dmax = -1.0
        for x in range(0, u):
            a = x * u - x * (x + 1) / 2
            b = R - x * (M - u) - x * (x + 1) / 2
            if b < 0:
                break
            dmax = max(dmax, min(a, b))
        best = dmax if best is None else min(best, dmax)
        if m > 3 * (k ** 0.5) + 10:
            break
    return best


def lag_from_delta(D, N, u):
    T = N + u - 1
    return 2 * T * D / u ** 2


if __name__ == "__main__":
    # (A)
    sets = [("optimal", rec[k]) for k in range(6, 29) if k in rec] + [("record", rec[k]) for k in sorted(rec) if 29 <= k <= 1000][::2]
    for kind, p in (("singer", 31), ("singer", 43), ("bose", 37)):
        ims, v = images(kind, p)
        for lam, D in ims[::20]:
            sets.append((kind, shortest_k_window(D, v, len(D) - 1)))
    viol = 0; n = 0
    for fam, A in sets:
        N = A[-1] + 1; u = math.isqrt(N - 1) + 1
        x, Dl, terms = measured_terms(A, u)
        for (m, M, H, lhs) in terms:
            n += 1; viol += lhs > H
    for k in range(6, 12):
        for A in json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k))[::3]:
            N = A[-1] + 1; u = math.isqrt(N - 1) + 1
            x, Dl, terms = measured_terms(A, u)
            for (m, M, H, lhs) in terms:
                n += 1; viol += lhs > H
    print("(A) Lemma T measured inequality: %d (set, m) readings, %d violations" % (n, viol))

    # (B) bound from (k, L) only vs S1 vs measured, per c bin, on populations and records
    print("(B) LAG(ceil sqrtN)/N: Lemma T bound from (k, L) | Lemma S1 bound | measured")
    for k in range(6, 12):
        R = json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k))
        byL = {}
        for A in R:
            byL.setdefault(A[-1], []).append(A)
        for L, rs in sorted(byL.items()):
            N = L + 1; u = math.isqrt(N - 1) + 1; T = N + u - 1; c = (k - math.sqrt(N)) / N ** 0.25
            bT = bound_kL(k, L, u)
            s1 = (2 * T / u ** 2) * (u * (u - 1) / 2 - (k * u - T) - Zmin(k, L, u))
            meas = max(ledger_float(A, u)["LAG"] for A in rs)
            if L in (min(byL), min(byL) + 2) or L == max(byL):
                print("   k=%2d L=%3d c=%.2f  T: %s   S1: %.3f   measured max %.3f  (%d rulers)" % (k, L, c, "%.3f" % (lag_from_delta(bT, N, u) / N) if bT is not None and bT >= 0 else "infeasible", s1 / N, meas / N, len(rs)))
    for kk in (29, 54, 89, 138, 293, 606, 1312, 2046, 3792):
        A = rec[kk]; N = A[-1] + 1; u = math.isqrt(N - 1) + 1; T = N + u - 1
        bT = bound_kL(kk, N - 1, u); s1 = (2 * T / u ** 2) * (u * (u - 1) / 2 - (kk * u - T) - Zmin(kk, N - 1, u))
        print("   record %4d c=%.2f  T: %.3f   S1: %.3f   measured %.4f" % (kk, cval(A), lag_from_delta(bT, N, u) / N, s1 / N, ledger_float(A, u)["LAG"] / N))

    # (C) the tight fake sets must be rejected
    print("(C) the round-3 tight fake sets (distinct gaps, <= 2 marks per window):")
    for uu in (20, 40, 80, 160):
        k = uu; m = uu // 2
        big = [uu + 1 + i for i in range(m)]; small = [uu - i for i in range(k - 1 - m)]
        gaps = []
        for i in range(k - 1):
            gaps.append(big[i // 2] if i % 2 == 0 and i // 2 < len(big) else small.pop(0) if small else big[i // 2])
        A = np.concatenate([[0], np.cumsum(gaps[:k - 1])]).astype(int).tolist(); N = A[-1] + 1; u = math.isqrt(N - 1) + 1
        x, Dl, terms = measured_terms(A, u)
        nv = sum(1 for t in terms if t[3] > t[2])
        bT = bound_kL(k, N - 1, u)
        print("   fake u=%3d: k=%d N=%d measured LAG/N %.3f | Lemma T inequality violated at %d of %d ranks | (k,L)-bound: %s"
              % (uu, k, N, ledger_float(A, u)["LAG"] / N, nv, len(terms), ("%.3f" % (lag_from_delta(bT, N, u) / N)) if bT is not None and bT >= 0 else "no Sidon set has this (k, L)"))
    # (D) asymptotic shape
    print("(D) asymptotic: t = (1-c^2)/2 (unused fraction of lags below sqrt N), LAG/N <= 2t - t^2:")
    for c in (0.3, 0.5, 0.6, 0.7, 0.8, 0.9, 0.9428):
        t = (1 - c * c) / 2; print("   c=%.4f  t=%.3f  LAG/N <= %.3f" % (c, t, 2 * t - t * t))
