# SCRIPT: R4_ARROW_SCAN
# (1) The arrow fingerprint as an extremality marker. For every multiplier image of Singer (g = 31, 37, 41, 43, 47) and
# Bose (p = 31, 37, 41, 43) sets, and k = (marks) - j for j = 0, 1, 2, take the image's shortest k-window (a Sidon ruler)
# and read: c (quality), O3 (triple-only arrow at u = sqrt(kN)), and three cheap competitors that a selection rule could
# also use: the interior Fano factor at u*, and the two outermost gaps over the mean gap.
# Written before running - the claim "O3 is an extremality marker" breaks if, within one (construction, g, j):
#   (a) Spearman(O3, c) is not consistently positive across the 27 families, or
#   (b) O3 adds nothing once the competitors are in (partial correlation ~ 0), or
#   (c) ranking images by O3 does not put the best (shortest) window in its top 10% more often than chance (10%).
# Usage: python3 r4_arrow_scan.py PART (0 or 1); then python3 r4_arrow_scan.py SUMMARY
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r4")
from r4_lib import *

FAMS = [("singer", 31), ("singer", 37), ("singer", 41), ("singer", 43), ("singer", 47), ("bose", 31), ("bose", 37), ("bose", 41), ("bose", 43)]


def spearman(x, y):
    rx = np.argsort(np.argsort(x)); ry = np.argsort(np.argsort(y))
    return float(np.corrcoef(rx, ry)[0, 1])


def partial(y, x, Z):
    Z1 = np.column_stack([np.ones(len(y))] + list(Z))
    ry = y - Z1 @ np.linalg.lstsq(Z1, y, rcond=None)[0]; rx = x - Z1 @ np.linalg.lstsq(Z1, x, rcond=None)[0]
    return float(np.corrcoef(rx, ry)[0, 1])


if __name__ == "__main__":
    part = sys.argv[1]
    if part != "SUMMARY":
        out = []
        for i, (kind, p) in enumerate(FAMS):
            if i % 2 != int(part):
                continue
            ims, v = images(kind, p)
            n = len(ims[0][1])
            for j in (0, 1, 2):
                kp = n - j
                for lam, D in ims:
                    A = shortest_k_window(D, v, kp)
                    u = ustar(A); g = np.diff(A); gm = g.mean()
                    out.append(dict(kind=kind, p=p, j=j, lam=lam, k=kp, N=A[-1] + 1, c=cval(A), O3=O3(A, u)[1],
                                    F=fano_at(A, u), end1=float((g[0] + g[-1]) / (2 * gm)), end3=float((g[:3].mean() + g[-3:].mean()) / (2 * gm))))
                print(kind, p, j, len(ims), flush=True)
        json.dump(out, open("/home/claude/bb/true_r4/r4_arrow_scan_%s.json" % part, "w"))
        sys.exit()
    R = json.load(open("/home/claude/bb/true_r4/r4_arrow_scan_0.json")) + json.load(open("/home/claude/bb/true_r4/r4_arrow_scan_1.json"))
    rows = []
    for kind, p in FAMS:
        for j in (0, 1, 2):
            rr = [r for r in R if r["kind"] == kind and r["p"] == p and r["j"] == j]
            c = np.array([r["c"] for r in rr]); o = np.array([r["O3"] for r in rr]); F = np.array([r["F"] for r in rr])
            e1 = np.array([r["end1"] for r in rr]); e3 = np.array([r["end3"] for r in rr])
            s = spearman(o, c); pc = partial(c, o, [F, e1, e3])
            top = int(np.argmax(c)); thr = np.quantile(o, 0.9)
            # top-10% c images: share also in the top-10% of O3 (chance 0.10)
            ct = c >= np.quantile(c, 0.9); prec = float(np.mean(o[ct] >= thr))
            sF = spearman(-F, c); s1 = spearman(-e3, c)
            rows.append(dict(kind=kind, p=p, j=j, n=len(rr), rho_O3=s, partial_O3=pc, best_in_top10=bool(o[top] >= thr), prec10=prec,
                             rho_negF=sF, rho_negend3=s1, best_O3_pct=float(np.mean(o <= o[top]))))
            print("%-6s %2d j=%d n=%4d | Spearman(O3,c) %+.3f  partial (given F, end gaps) %+.3f | best image O3 percentile %.2f | top-10%% c in top-10%% O3: %.2f | competitors: Spearman(-F,c) %+.3f  Spearman(-end3,c) %+.3f"
                  % (kind, p, j, len(rr), s, pc, rows[-1]["best_O3_pct"], prec, sF, s1))
    for key in ("rho_O3", "partial_O3", "prec10", "best_O3_pct", "rho_negF", "rho_negend3"):
        v = np.array([r[key] for r in rows])
        print("ALL 27 families: %-12s median %+.3f  positive in %d of 27" % (key, np.median(v), (v > (0.1 if key == "prec10" else 0.5 if key == "best_O3_pct" else 0)).sum()))
    json.dump(rows, open("/home/claude/bb/true_r4/r4_arrow_scan_summary.json", "w"), indent=0)
