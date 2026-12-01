# SCRIPT: BRK2_WITNESS
# The variance-witness verdict, attacked at other window lengths, other reaches and in combination.
# Per window t (sampled): a_t; push WR, pull WL; WL*WR; F^2 = (WR-WL)^2; the two books E_minus, E_plus (r2_lib);
# my round-1 rank-one wall weight WB = E_B, its outside part WBo, the phase-turned WC (wall_lib eye_walls.per_window);
# feedback depth-1 push + pull (r2_lib.feedback series, only at s = u).
# Readings: single-feature rho^2 = corr(a, W)^2; the best linear combination R^2 (a regressed on all features at once:
# the combined witness W* = fitted value has rho^2(a, W*) = R^2); and eta^2(W*|a), the share of W*'s own variance that is a
# function of a_t. Derived bound (law of total covariance): rho^2(a, W) <= eta^2(W | a) for ANY W, so a witness certifying
# a fraction rho^2 of the variance is at least that much a function of a_t itself.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r1")
from r2_lib import window_series, feedback, random_matched
from eye_walls import per_window
from wall_lib import exact_optima, load_records, singer, best_cut

def eta2(W, a):
    vals = np.unique(a); m = W.mean(); tot = ((W - m) ** 2).sum()
    if tot == 0:
        return float("nan")
    b = sum(((W[a == v].mean() - m) ** 2) * (a == v).sum() for v in vals)
    return float(b / tot)

def r2(y, X):
    X = np.column_stack([np.ones(len(y)), X]); c, *_ = np.linalg.lstsq(X, y, rcond=None); f = X @ c
    return float(1 - ((y - f) ** 2).sum() / ((y - y.mean()) ** 2).sum()), f

rng = np.random.default_rng(17)
rec = {k: A for k, L, A in load_records()}
S, v = singer(61)
sets = [("opt20", exact_optima()[20]), ("opt28", exact_optima()[28]), ("rec89", rec[89]), ("rec179", rec[179]),
        ("rec361", rec[361]), ("singer61", best_cut(S, v))]
sets += [("rand_" + n, random_matched(A, rng)) for n, A in sets]
out = []
for name, A in sets:
    k = len(A); N = A[-1] + 1
    ugrid = {"sqrtN": int(round(N ** .5)), "N34/2": int(round(N ** .75 / 2)), "N34": int(round(N ** .75)),
             "sqrtkN": int(round(math.sqrt(k * N))), "2N34": int(round(min(N - 2, 2 * N ** .75)))}
    for ul, u in ugrid.items():
        stride = max(1, (N + u) // 700)
        for sl, s in (("u/4", max(2, u // 4)), ("u/2", max(2, u // 2)), ("u", u), ("2u", 2 * u)):
            ts = np.arange(-(u - 1), N, stride)
            ws = window_series(A, u, s, ts, books=True)
            Rw, _, _ = per_window(A, u, s=s, tstride=stride)
            a = ws[:, 0]; WL = ws[:, 1]; WR = ws[:, 2]; Em = ws[:, 3]; Ep = ws[:, 4]
            WB = Rw[:, 3]; WBo = Rw[:, 4]; WC = Rw[:, 5]
            feats = {"WL+WR": WL + WR, "WLxWR": WL * WR, "F2": (WR - WL) ** 2, "Em": Em, "Ep": Ep, "WB": WB, "WBo": WBo, "WC": WC}
            if s == u and N < 40000:
                _, _, ser = feedback(A, u, u, 1, beta=1.0 / (u * max(1e-9, k * u / (N + u - 1))), sample=ts)
                feats["FB1"] = np.array([ser[int(t)][1][1] + ser[int(t)][2][1] for t in ts])
            single = {f: (float(np.corrcoef(a, x)[0, 1] ** 2) if x.std() > 0 else float("nan")) for f, x in feats.items()}
            X = np.column_stack([x for x in feats.values() if x.std() > 0])
            R2, fit = r2(a, X)
            # same combination without the features that contain -a(a-1) at s >= u (WL+WR) or are products with a: WB family
            out.append(dict(set=name, k=k, N=N, u=u, ulab=ul, s=s, slab=sl, single=single, R2_comb=R2, eta2_comb=eta2(fit, a)))
    best = max((r for r in out if r["set"] == name), key=lambda r: r["R2_comb"])
    print("%-14s best combined R^2 %.3f (u=%s, s=%s), eta^2 of the combination %.3f; best single %s" %
          (name, best["R2_comb"], best["ulab"], best["slab"], best["eta2_comb"],
           max(((f, v) for r in out if r["set"] == name for f, v in r["single"].items() if v == v), key=lambda z: z[1])))
    sys.stdout.flush()
json.dump(out, open("/home/claude/bb/true_r2_break/brk2_witness_out.json", "w"), indent=0)
