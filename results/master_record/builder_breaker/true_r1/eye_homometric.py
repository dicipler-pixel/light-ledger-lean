# SCRIPT: EYE_HOMOMETRIC
# Step 4: every eye on the homometric pair R={0,2,7,18,22,31}, S={0,2,15,20,24,31} (same difference set, same N=32).
# An eye that is a function of the difference multiset (plus N) must read the same on both. Exact rationals throughout.
import sys
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import HOMO_R, HOMO_S


def counts(A, N, u):
    return [(t, sum(1 for x in A if t <= x <= t + u - 1)) for t in range(-(u - 1), N)]


def eyes(A, u, s=None):
    N = max(A) + 1
    k = len(A)
    T = N + u - 1
    if s is None:
        s = max(2, u // 2)
    W = counts(A, N, u)
    abar = Fr(k * u, T)
    S2 = sum(a * a for _, a in W)
    S3 = sum(a * (a - 1) * (a - 2) // 6 for _, a in W)
    # third-order rank-gap identity: sum_t C(a_t,3) = sum_{i<j, d<u} (u-d)(j-i-1)
    A = sorted(A)
    rhs = sum((u - (A[j] - A[i])) * (j - i - 1) for i in range(k) for j in range(i + 1, k) if A[j] - A[i] < u)
    assert S3 == rhs
    Vint = sum((a - abar) ** 2 for t, a in W if t >= 0 and t + u <= N)
    Vedge = sum((a - abar) ** 2 for t, a in W if not (t >= 0 and t + u <= N))
    WA = []; WB = []; WC = []; WBo = []
    for t, a in W:
        ins = [x for x in A if t <= x <= t + u - 1]
        outs = [y for y in A if y not in ins]
        WA.append(sum(1 for x in ins for y in outs if abs(x - y) < s))
        if a:
            n = {z: sum(1 for x in ins if 0 < abs(x - z) < s) for z in A}
            tau = Fr(sum(n[z] for z in ins), a)
            WB.append(Fr(sum(v * v for v in n.values()), a) - tau * tau)
            WBo.append(Fr(sum(n[z] ** 2 for z in outs), a))
            ph = {x: np.exp(2j * np.pi * x / u) for x in ins}
            m = {z: sum(ph[x] for x in ins if 0 < abs(x - z) < s) for z in A}
            tc = sum((np.conj(ph[z]) * m[z]).real for z in ins) / a
            WC.append(sum(abs(v) ** 2 for v in m.values()) / a - tc * tc)
        else:
            WB.append(Fr(0)); WBo.append(Fr(0)); WC.append(0.0)
    covA = sum((a - abar) * w for (t, a), w in zip(W, WA))
    covB = sum((a - abar) * w for (t, a), w in zip(W, WB))
    return dict(S2=S2, S3=S3, Vint=Vint, Vedge=Vedge, sumWA=sum(WA), sumWA2=sum(w * w for w in WA),
                sumWB=sum(WB), sumWBo=sum(WBo), sumWC=round(float(sum(WC)), 9), covA=covA, covB=covB)


if __name__ == "__main__":
    keys = ["S2", "S3", "Vint", "Vedge", "sumWA", "sumWA2", "sumWB", "sumWBo", "sumWC", "covA", "covB"]
    sep = {kk: [] for kk in keys}
    for u in range(2, 32):
        er, es = eyes(HOMO_R, u), eyes(HOMO_S, u)
        for kk in keys:
            if er[kk] != es[kk]:
                sep[kk].append(u)
        if u in (4, 6, 8, 12, 16):
            print("u=%2d" % u, " | ".join("%s R=%s S=%s" % (kk, str(er[kk])[:10], str(es[kk])[:10]) for kk in keys))
    print()
    for kk in keys:
        print("%-7s separates R from S at %2d of 30 window lengths: %s" % (kk, len(sep[kk]), sep[kk][:12]))
