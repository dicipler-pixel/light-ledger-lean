# SCRIPT: EYE_RANK_LEDGER
# The label-space bubble: the original Erdos-Turan (1941) argument, written as an exact ledger with positional slack.
# A = {a_1 < ... < a_k}, a_1 = 0, a_k = L = N-1. For 1 <= m <= k-1:
#   M_m   = sum_{j=1..m} (k-j)                      number of spans of rank <= m (all distinct: Sidon)
#   Sig_m = sum_{j=1..m} sum_i (a_{i+j} - a_i)        their total
#   B_j   = sum_{i<=j} a_i + sum_{i>k-j} (L - a_i)    END MASS of the first and last j marks against the outer wall
#   H_m   = Sig_m - M_m(M_m+1)/2 >= 0                 HOLE EXCESS: how far the spans sit above {1..M_m}
# Exact identity:  M_m(M_m+1)/2 + H_m + sum_{j<=m} B_j = L m(m+1)/2.
# Dropping H and B gives Erdos-Turan: k <= sqrt(L(m+1)/m) + (m+1)/2.
# phi_m = 2(H_m + sum B_j)/(L m (m+1)) is the fraction of the budget that is slack; the exponent moves only if phi_m * m -> 1.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import *


def rank_ledger(A, m):
    A = np.asarray(sorted(A), dtype=np.int64)
    k = len(A); L = int(A[-1])
    M = sum(k - j for j in range(1, m + 1))
    Sig = sum(int((A[j:] - A[:-j]).sum()) for j in range(1, m + 1))
    pre = np.cumsum(A); suf = np.cumsum((L - A)[::-1])
    Bs = [int(pre[j - 1] + suf[j - 1]) for j in range(1, m + 1)]
    B = sum(Bs)
    H = Sig - M * (M + 1) // 2
    assert 2 * Sig == 2 * H + M * (M + 1)
    assert M * (M + 1) // 2 + H + B == L * m * (m + 1) // 2, "rank ledger failed"
    tot = L * m * (m + 1) / 2
    # uniform-density reference for the end mass: marks at i*g, g = L/(k-1): B_j ~ g j (j-1), sum_j ~ g m^3/3
    g = L / (k - 1)
    Bunif = sum(g * j * (j - 1) for j in range(1, m + 1))
    ET_k = math.sqrt(L * (m + 1) / m) + (m + 1) / 2
    return dict(k=k, N=L + 1, m=m, M=M, H=H, B=B, phi=(H + B) / tot, phiH=H / tot, phiB=B / tot,
                phi_times_m=(H + B) / tot * m, B_over_unif=B / Bunif if Bunif else float("nan"), ET_k=ET_k)


def datasets():
    D = []
    for k, A in exact_optima().items():
        D.append(("optimal", k, A))
    for k, L, A in load_records():
        if k >= 29:
            D.append(("record", k, A))
    for q in (31, 61, 101, 151, 199):
        S, v = singer(q)
        D.append(("singer_cut", q + 1, best_cut(S, v)))
    for q in (31, 61, 101):
        B, m = bose(q)
        D.append(("bose_cut", q, best_cut(B, m)))
    for p in (31, 61, 101):
        D.append(("welch_costas", p - 1, welch_costas_sidon(p)))
    D.append(("homometric_R", 6, HOMO_R)); D.append(("homometric_S", 6, HOMO_S))
    return D


if __name__ == "__main__":
    out = []
    for name, k, A in datasets():
        N = A[-1] + 1
        ms = sorted(set(max(1, min(k - 1, int(round(x * N ** 0.25)))) for x in (0.5, 1, 2)))
        for m in ms:
            r = rank_ledger(A, m); r["set"] = name; out.append(r)
    json.dump(out, open("/home/claude/bb/true_r1/eye_rank_ledger_out.json", "w"), indent=0)
    show = {6, 10, 14, 18, 21, 24, 28, 29, 54, 89, 138, 179, 293, 361, 538, 606, 833, 1312, 1601, 2046, 3792}
    print("%-13s %5s %9s %4s | %7s %7s %7s | %7s %6s" % ("set", "k", "N", "m", "phiH*m", "phiB*m", "phi*m", "B/unif", "H/(H+B)"))
    for r in out:
        if r["set"] in ("optimal", "record") and r["k"] not in show:
            continue
        print("%-13s %5d %9d %4d | %7.3f %7.3f %7.3f | %7.3f %6.2f" % (r["set"], r["k"], r["N"], r["m"], r["phiH"] * r["m"],
              r["phiB"] * r["m"], r["phi_times_m"], r["B_over_unif"], r["H"] / max(1, r["H"] + r["B"])))
