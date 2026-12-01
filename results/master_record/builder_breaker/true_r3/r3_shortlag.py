# SCRIPT: R3_SHORTLAG
# Attack on the short-lag lemma (near-extremal rulers use almost every lag below sqrt N), u = ceil(sqrt N).
# Exact facts used (derived in BUILD_TRUE_R3 section 4):
#  (a) P(u) = sum_t C(a_t, 2) (Theorem D, r = 2) and LAG(u) = (2T/u^2) (u(u-1)/2 - P(u)).
#  (b) Tangent ladder: for integers i >= 0, C(i,2) >= (i-1) + 1[i=0], so P(u) >= k u - T + n0, n0 = number of empty windows.
#  (c) Empty windows of length u sit inside gaps: n0 = sum over consecutive gaps G of (G - u)_+.
#  (d) Sidon: the k-1 gaps are distinct positive integers summing to L = N-1, so n0 >= Zmin(k, L, u), computed exactly below.
# Lemma S1: LAG(u) <= (2T/u^2) (u(u-1)/2 - (k u - T) - Zmin).   Second rung (rank-2 spans): C(i,2) >= 2i - 3 + 2*1[i=0] + 1[i=1]
# and n1 + 2 n0 = sum over rank-2 spans S of (S - u)_+  (interior windows), giving P >= 2ku - 3T + sum (S2 - u)_+ ; read on data.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import exact_optima, load_records, singer, bose, best_cut

def Zmin(k, L, u):
    g = k - 1; best = None
    for m in range(0, g + 1):           # m gaps above u, g - m gaps at most u
        nb = g - m
        if nb > u:
            continue
        maxbelow = sum(range(u - nb + 1, u + 1))
        need = L - m * u - maxbelow     # excess that must sit above u
        if m == 0 and need > 0:
            continue
        X = max(m * (m + 1) // 2, need)
        best = X if best is None else min(best, X)
    return best

def readings(A):
    A = np.asarray(sorted(A)); k = len(A); N = int(A[-1]) + 1; L = N - 1; u = math.isqrt(N - 1) + 1; T = N + u - 1
    used = np.zeros(u, bool)
    for i in range(k - 1):
        d = A[i + 1:] - A[i]; d = d[d < u]; used[d] = True
    dd = np.arange(1, u); P = int(np.sum((u - dd) * used[1:])); Delta = u * (u - 1) // 2 - P
    LAG = 2 * T * Delta / u ** 2
    G = np.diff(A); n0 = int(np.sum(np.maximum(G - u, 0)))
    S2 = A[2:] - A[:-2]; r2 = int(np.sum(np.maximum(S2 - u, 0)))
    zmin = Zmin(k, L, u)
    P_S1 = k * u - T + zmin; P_S1own = k * u - T + n0; P_R2own = 2 * k * u - 3 * T + r2
    bound = lambda Pl: 2 * T / u ** 2 * (u * (u - 1) / 2 - max(Pl, 0))
    c = (k - math.sqrt(N)) / N ** 0.25
    return dict(k=k, N=N, u=u, c=c, LAG_over_N=LAG / N, S1_bound_over_N=bound(P_S1) / N, S1_own_gaps_over_N=bound(P_S1own) / N,
                rank2_own_over_N=bound(P_R2own) / N, Zmin_over_N=zmin / N, n0_over_N=n0 / N)

if __name__ == "__main__":
    rows = []
    for k, A in exact_optima().items():
        rows.append(("optimal", readings(A)))
    for k, L, A in load_records():
        if k >= 29:
            rows.append(("record", readings(A)))
    for q in (31, 61, 101, 151, 199):
        S, v = singer(q); rows.append(("singer", readings(best_cut(S, v))))
    out = [dict(fam=f, **r) for f, r in rows]
    json.dump(out, open("/home/claude/bb/true_r3/r3_shortlag_out.json", "w"), indent=0)
    print("u = ceil(sqrt N). Columns: measured LAG/N | Lemma S1 universal bound/N | S1 with the ruler's own gaps | rank-2 rung with own spans | Zmin/N")
    for f, r in rows:
        if f != "record" or r["k"] in (29, 54, 89, 138, 293, 606, 1312, 2046, 3792):
            print("%-8s k=%5d c=%.2f  LAG/N %.4f | S1 %.3f | S1-own %.3f | rank2-own %.3f | Zmin/N %.3f" % (f, r["k"], r["c"], r["LAG_over_N"], r["S1_bound_over_N"], r["S1_own_gaps_over_N"], r["rank2_own_over_N"], r["Zmin_over_N"]))
    for f in ("optimal", "record", "singer"):
        s = [r for ff, r in rows if ff == f]
        print("%-8s n=%3d: S1 bound/N median %.3f (range %.3f-%.3f); measured LAG/N max %.4f; violations of S1: %d" % (
            f, len(s), np.median([r["S1_bound_over_N"] for r in s]), min(r["S1_bound_over_N"] for r in s), max(r["S1_bound_over_N"] for r in s),
            max(r["LAG_over_N"] for r in s), sum(r["LAG_over_N"] > r["S1_bound_over_N"] + 1e-12 for r in s)))
