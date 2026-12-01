# SCRIPT: BRK_DUAL_FLOW
# Jeromie's added direction: push and pull from both walls, signed (direction-aware) flow, back-reaction / feedback,
# and the two books E_minus = (1/8)||[K,K*]||^2, E_plus = (1/8)||K^2 - K*^2||^2 (atlas B183-B193).
#
# Per window I_t = [t, t+u-1], reach s:
#   WL(t) = #{x inside, y outside on the LEFT,  |x-y| < s}   (pull in across the left wall)
#   WR(t) = #{x inside, y outside on the RIGHT, |x-y| < s}   (push out across the right wall)
#   F(t)  = WR(t) - WL(t)                                     signed two-wall flow
#   K_t   = wall block of the DIRECTED short-lag kernel D (D[x,y] = 1 when 0 < y-x < s) on the local marks:
#           K = W D (1-Pi) + (1-Pi) D W, W = diag(state on inside marks), Pi = inside indicator.  Not normal in general.
#           Books: E_minus = ||[K,K^T]||^2/8, E_plus = ||K^2 - K^T^2||^2/8; budget identity E_minus+E_plus = ||HA||^2+||AH||^2,
#           H = (K+K^T)/2, A = (K-K^T)/2 (checked every window).
#   Feedback (back-reaction) state w_t: start w = indicator of the first non-empty window, then each slide step
#           w <- restrict to new window( w + beta * Hs w ), new marks entering get weight 1/sqrt(a), renormalise to unit length.
#           Hs = symmetric short-lag kernel. The weight a mark carries depends on what was inside before: path-dependent.
#           Feedback wall readings: FL, FR = ||left-outside part of Hs w||^2, ||right-outside part||^2, FF = FR - FL.
#
# PREDICTIONS WRITTEN BEFORE RUNNING (each can fail):
#  P1 (derived): sum_t F(t) = 0 exactly for every finite set and every u, s (each close pair is crossed once each way:
#     min(d,u) windows hold y without x on the left, min(d,u) hold x without y on the right). Fails if any nonzero.
#  P2 (Theorem C): sum_t WL and sum_t WR are each blind on the homometric pair. Fails if they separate it.
#  P3 (outside Theorem C, order 3): sum_t a_t F(t) separates the homometric pair at some u, and flips sign under reflection.
#  P4 (order 3-4): coordinate books sum_t E_minus, sum_t E_plus separate the pair; feedback readings separate it.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import *


def window_rows(A, u, s=None, beta=0.5, tstride=1, ts=None):
    A = np.asarray(sorted(A), dtype=np.int64); N = int(A[-1]) + 1
    if s is None:
        s = max(2, u // 2)
    if ts is None:
        ts = np.arange(-(u - 1), N, tstride)
    w = {}  # feedback state: mark -> weight
    rows = []
    budget_err = 0.0
    for t in ts:
        lo, hi = int(t), int(t) + u - 1
        jL = np.searchsorted(A, lo - s + 1, "left"); jR = np.searchsorted(A, hi + s - 1, "right")
        loc = A[jL:jR]
        ins_m = (loc >= lo) & (loc <= hi); lef_m = loc < lo; rig_m = loc > hi
        a = int(ins_m.sum())
        dd = loc[None, :] - loc[:, None]  # dd[i,j] = loc[j]-loc[i]
        Dm = ((dd > 0) & (dd < s)).astype(float)
        Hs = ((np.abs(dd) > 0) & (np.abs(dd) < s)).astype(float)
        WL = float(Hs[np.ix_(ins_m, lef_m)].sum()); WR = float(Hs[np.ix_(ins_m, rig_m)].sum())
        # feedback state update
        if a == 0:
            w = {}; rows.append((t, 0, WL, WR, 0, 0, 0, 0, 0, 0, 0)); continue
        vec = np.array([w.get(int(x), 0.0) for x in loc])
        if vec[ins_m].sum() == 0:
            vec = ins_m.astype(float)
        else:
            vec = vec + beta * (Hs @ vec)
            vec[~ins_m] = 0.0
            newm = ins_m & (np.array([int(x) not in w for x in loc]))
            vec[newm] = 1.0 / math.sqrt(a)
        vec = vec / np.linalg.norm(vec)
        w = {int(x): float(vv) for x, vv in zip(loc, vec) if vv > 0}
        hv = Hs @ vec
        FL = float((hv[lef_m] ** 2).sum()); FR = float((hv[rig_m] ** 2).sum())
        books = []
        for weights in (ins_m.astype(float), vec):
            Wd = np.diag(weights); Out = np.diag((~ins_m).astype(float))
            K = Wd @ Dm @ Out + Out @ Dm @ Wd
            C = K @ K.T - K.T @ K; Q = K @ K - K.T @ K.T
            Em = float((C * C).sum()) / 8; Ep = float((Q * Q).sum()) / 8
            Hh = (K + K.T) / 2; Aa = (K - K.T) / 2
            bud = float(((Hh @ Aa) ** 2).sum() + ((Aa @ Hh) ** 2).sum())
            budget_err = max(budget_err, abs(Em + Ep - bud))
            books += [Em, Ep]
        rows.append((t, a, WL, WR, FL, FR, books[0], books[1], books[2], books[3], 1))
    return np.array(rows, dtype=float), budget_err


def sums(R):
    a = R[:, 1]; WL = R[:, 2]; WR = R[:, 3]; F = WR - WL
    return dict(sumF=F.sum(), sumWL=WL.sum(), sumWR=WR.sum(), sum_aF=(a * F).sum(), sumF2=(F * F).sum(), sumWLWR=(WL * WR).sum(),
                sumEm=R[:, 6].sum(), sumEp=R[:, 7].sum(), sumEm_fb=R[:, 8].sum(), sumEp_fb=R[:, 9].sum(),
                sumFF=(R[:, 5] - R[:, 4]).sum(), sumFLFR=(R[:, 4] + R[:, 5]).sum())


if __name__ == "__main__":
    SREACH = sys.argv[1] if len(sys.argv) > 1 else "half"
    HR = [0, 2, 7, 18, 22, 31]; HS = [0, 2, 15, 20, 24, 31]; MR = sorted(31 - x for x in HR)
    keys = list(sums(window_rows(HR, 5)[0]).keys())
    sep = {kk: [] for kk in keys}; maxF = 0.0; mirror_flip = 0; mirror_tot = 0; berr = 0.0
    for u in range(2, 32):
        sr = None if SREACH == 'half' else u
        Rr, e1 = window_rows(HR, u, sr); Rs, e2 = window_rows(HS, u, sr); Rm, e3 = window_rows(MR, u, sr)
        if u in (8, 12, 20): print('   u=%d reach=%s  R: sumEm=%.4g sumEp=%.4g sum_aF=%g | S: sumEm=%.4g sumEp=%.4g sum_aF=%g' % (u, SREACH, sums(Rr)['sumEm'], sums(Rr)['sumEp'], sums(Rr)['sum_aF'], sums(Rs)['sumEm'], sums(Rs)['sumEp'], sums(Rs)['sum_aF']))
        berr = max(berr, e1, e2, e3)
        a, b, m = sums(Rr), sums(Rs), sums(Rm)
        maxF = max(maxF, abs(a["sumF"]), abs(b["sumF"]))
        for kk in keys:
            if abs(a[kk] - b[kk]) > 1e-9 * max(1, abs(a[kk])):
                sep[kk].append(u)
        if abs(a["sum_aF"]) > 0:
            mirror_tot += 1; mirror_flip += abs(a["sum_aF"] + m["sum_aF"]) < 1e-9
    print("P1 max |sum_t F| over u=2..31 on both sets: %.3g" % maxF)
    print("budget identity max error: %.3g" % berr)
    for kk in keys:
        print("  %-9s separates R from S at %2d of 30 u: %s" % (kk, len(sep[kk]), sep[kk][:10]))
    print("P3 mirror: sum a_t F flips sign under reflection at %d of %d u where nonzero" % (mirror_flip, mirror_tot))
    # random-set check of P1
    rng = np.random.default_rng(3); worst = 0
    for _ in range(200):
        N = int(rng.integers(20, 200)); k = int(rng.integers(3, 15))
        A = sorted(set([0, N - 1] + rng.choice(N, k, replace=False).tolist()))
        u = int(rng.integers(1, N + 3)); s = int(rng.integers(2, N + 3))
        R, _ = window_rows(A, u, s)
        worst = max(worst, abs((R[:, 3] - R[:, 2]).sum()))
    print("P1 on 200 random sets / u / s: max |sum_t F| = %g" % worst)
