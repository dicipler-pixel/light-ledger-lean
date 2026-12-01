# SCRIPT: R2_EYES
# Every eye on every data set, each beside its nulls. Per set (window length u* = sqrt(kN), reach s = u for the flows):
#   two-wall ledger: EDGE_L, EDGE_R as shares of the slack, wall asymmetry (EDGE_L - EDGE_R)/(EDGE_L + EDGE_R)
#   orientation: corr(a_t, F_t), F = WR - WL (mirror-odd; its sum against a_t is the exact triple sum T3)
#   witness efficiencies rho^2 = corr(a_t, G_t)^2 for the even dual quantities G = F^2, WL*WR, WL+WR, E_minus, E_plus
#     (the single inequality each would feed:  V >= Cov(a,G)^2 / Var(G),  i.e. it certifies the fraction rho^2 of V)
#   end gaps: first and last gap, and the mean of the first 3 / last 3 gaps, over the mean gap
#   Conjecture 2 readings (EDGE+LAG)/u at u = N^(3/4)/2, N^(3/4), u*, 2 N^(3/4); short-lag reading LAG(sqrt N)/N
# Nulls: matched random k-subsets (same k, N, endpoints kept; NOT Sidon), the mirror image, shortest windows of Singer dilates.
# Usage: python3 r2_eyes.py PART  (PART 0..3 splits the data sets between four runs)
import sys, math, json, time
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2")
from r2_lib import *


def edge_lr(A, u):
    A = sorted(A); k = len(A); N = A[-1] + 1; T = N + u - 1
    t, a = counts(A, N, u); abar = k * u / T
    left = t < 0; right = (t + u > N) & (t >= 0)
    return T * float(((a[left] - abar) ** 2).sum()) / u ** 2, T * float(((a[right] - abar) ** 2).sum()) / u ** 2


def eyes(A, books_nmax=800, sidon=True):
    A = sorted(A); k = len(A); N = A[-1] + 1
    us = int(round(math.sqrt(k * N)))
    out = dict(k=k, N=N, c=(k - math.sqrt(N)) / N ** 0.25, u=us)
    g = np.diff(A); gm = g.mean()
    out.update(first_gap=float(g[0] / gm), last_gap=float(g[-1] / gm), first3=float(g[:3].mean() / gm), last3=float(g[-3:].mean() / gm))
    if sidon:
        L = ledger_float(A, us); EL, ER = edge_lr(A, us)
        out.update(edge_sh=L["edge_sh"], lag_sh=L["lag_sh"], int_sh=L["int_sh"], EL_sh=EL / L["slack"], ER_sh=ER / L["slack"],
                   wall_asym=(EL - ER) / (EL + ER) if EL + ER > 0 else float("nan"))
        c2 = {}
        for lab, x in (("0.5N^3/4", 0.5), ("N^3/4", 1.0), ("2N^3/4", 2.0)):
            u = max(2, min(N - 1, int(round(x * N ** 0.75))))
            c2[lab] = ledger_float(A, u)["el_over_u"]
        c2["u*"] = L["el_over_u"]
        out["conj2"] = c2
        u0 = max(2, int(round(math.sqrt(N))))
        L0 = ledger_float(A, u0)
        out.update(lag_sqrtN_over_N=L0["LAG"] / N, int_sh_sqrtN=L0["int_sh"], Fint_sqrtN=L0["F_int"])
    ts = sample_ts(N, us, books_nmax)
    W = window_series(A, us, us, ts, books=True)
    a, WL, WR, Em, Ep = W.T
    F = WR - WL
    out.update(orient=float(np.corrcoef(a, F)[0, 1]) if F.std() > 0 else 0.0,
               rho2_F2=rho2(a, F * F), rho2_push_pull=rho2(a, WL * WR), rho2_plain=rho2(a, WL + WR),
               rho2_Eminus=rho2(a, Em), rho2_Eplus=rho2(a, Ep), plus_share=float(Ep.sum() / max(1e-12, Em.sum() + Ep.sum())))
    return out


if __name__ == "__main__":
    part = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    rng = np.random.default_rng(100 + part)
    D = datasets()
    # shortest-window selection sets (the record-making selection) and random windows from the same cyclic sets
    for p in (61, 101):
        S, v = singer2(p)
        units = [l for l in range(2, v) if math.gcd(l, v) == 1]
        for lam in rng.choice(units, 6, replace=False).tolist():
            Dl = sorted(lam * x % v for x in S); kp = int(round(0.8 * (p + 1)))
            D.append(("short%d_x%d" % (p, lam), "shortest", shortest_window(Dl, v, kp)[0]))
            D.append(("randwin%d_x%d" % (p, lam), "random_window", random_window(Dl, v, kp, rng)))
    D = [d for i, d in enumerate(D) if i % 4 == part]
    out = []
    t0 = time.time()
    for name, kind, A in D:
        e = eyes(A); e.update(name=name, kind=kind)
        out.append(e)
        if kind in ("optimal", "big") or name in ("rec606", "rec2046", "rec3792") or (kind == "record" and len(A) % 50 == 0):
            # nulls for this set: mirror and one matched random set
            m = eyes(mirror(A)); m.update(name=name + "_mirror", kind="mirror"); out.append(m)
        r = eyes(random_matched(A, rng), sidon=False); r.update(name=name + "_random", kind="random_matched", parent_kind=kind); out.append(r)
        print("%-18s %-14s k=%5d u=%7d | EDGE_L %.2f EDGE_R %.2f asym %+.2f | orient %+.3f | rho2 F2 %.2f pp %.2f plain %.2f E- %.2f E+ %.2f | plus %.3f | %.0fs"
              % (name, kind, e["k"], e["u"], e.get("EL_sh", float("nan")), e.get("ER_sh", float("nan")), e.get("wall_asym", float("nan")),
                 e["orient"], e["rho2_F2"], e["rho2_push_pull"], e["rho2_plain"], e["rho2_Eminus"], e["rho2_Eplus"], e["plus_share"], time.time() - t0), flush=True)
    json.dump(out, open("/home/claude/bb/true_r2/r2_eyes_out_%d.json" % part, "w"), indent=0, default=float)
