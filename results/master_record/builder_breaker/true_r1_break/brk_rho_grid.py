# SCRIPT: BRK_RHO_GRID
# (a) The builder's witness efficiencies rho^2 (section 4) on records ABOVE 361 marks, at four window lengths and three reaches.
#     Uses the builder's own per_window() (read-only import) so the numbers are comparable. Fails the builder's
#     "no genuine cross-wall reading above 0.59" if WA, WB, WBo or WC exceed it anywhere.
# (b) Null for the two-books plus share and orientation: uniformly random k-subsets with matched k, N (not Sidon).
#     If the rulers' plus share sits inside the random band, the plus share is a density reading, not a Sidon reading.
import sys, math, json
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1_break")
sys.path.insert(1, "/home/claude/bb/true_r1")
from brk_lib import load_records
from eye_walls import per_window, stats
from brk_dual_rulers import eyes

rec = load_records()
out = {"rho": [], "null": []}
mx = {}
for k in (606, 1312, 2046):
    A = rec[k]; N = A[-1] + 1
    for lab, u in (("sqrtN", int(round(N ** 0.5))), ("0.25N^3/4", int(round(0.25 * N ** 0.75))), ("N^3/4", int(round(N ** 0.75))), ("u*", int(round(math.sqrt(k * N))))):
        for sl, s in (("u/4", max(2, u // 4)), ("u/2", max(2, u // 2)), ("u", u)):
            stride = max(1, (N + u) // 2500)
            R, _, _ = per_window(A, u, s=s, tstride=stride)
            st = stats(R)
            row = dict(k=k, u=u, ulab=lab, s=sl, **{nm: st[nm].get("rho2", float("nan")) for nm in ("WA", "WB", "WBo", "WC", "WI", "WN")})
            out["rho"].append(row)
            for nm in ("WA", "WB", "WBo", "WC"):
                if not math.isnan(row[nm]) and row[nm] > mx.get(nm, (0,))[0]:
                    mx[nm] = (row[nm], k, lab, sl)
            print("k=%4d %-9s s=%-3s  WA %.2f WB %.2f WBo %.2f WC %.2f | WI %.2f WN %.2f" % (k, lab, sl, row["WA"], row["WB"], row["WBo"], row["WC"], row["WI"], row["WN"]))
print("max genuine cross-wall rho^2:", mx)

rng = np.random.default_rng(17)
for (k, N) in ((28, 586), (89, 6779)):
    vals = []
    for _ in range(12):
        A = sorted(set([0, N - 1] + rng.choice(np.arange(1, N - 1), k - 2, replace=False).tolist()))
        u = int(round(math.sqrt(k * N)))
        e = eyes(A, u, u, max(1, (N + u) // 3000))
        vals.append((e["plus_share"], abs(e["orient"]), e["rho2_fb"]))
    v = np.array(vals)
    out["null"].append(dict(k=k, N=N, plus_share=(v[:, 0].min(), v[:, 0].mean(), v[:, 0].max()), abs_orient=(v[:, 1].mean(), v[:, 1].max()), rho2_fb=(v[:, 2].mean(), v[:, 2].max())))
    print("random k=%d N=%d (12 draws): plus_share %.3f-%.3f (mean %.3f); |orient| mean %.3f max %.3f; feedback rho2 mean %.2f max %.2f"
          % (k, N, v[:, 0].min(), v[:, 0].max(), v[:, 0].mean(), v[:, 1].mean(), v[:, 1].max(), v[:, 2].mean(), v[:, 2].max()))
json.dump(out, open("/home/claude/bb/true_r1_break/brk_rho_grid_out.json", "w"), indent=1, default=float)
