# SCRIPT: BRK_POPULATION
# Attacks 3 and 6 on whole populations of Golomb rulers (every ruler of k marks with length up to G(k)+extra).
# (a) Conjecture 2 floor: min over rulers of (EDGE+LAG)/u at every u from sqrt(N) to 2 N^(3/4); is the optimum the floor?
# (b) Is the EDGE / LAG / INTERIOR split forced by (k, N)?  Spread of shares among rulers with the SAME k and N
#     (so the same E and the same slack). If the spread is near zero, the split is read-back of (k, N).
#     How much of the EDGE share is explained by end mass alone (R^2 of a straight-line fit)?
# (c) End crowding: END MASS / uniform at m ~ N^(1/4) for the optimum versus every longer ruler, and versus
#     uniformly random k-subsets with the same endpoints (not Sidon; their expected ratio is 1 by symmetry).
# Each reading can fail: (a) fails Conjecture-2-as-measured if some ruler sits far below the optimum's floor;
# (b) fails the builder's 'split carries information' if spreads are ~0 or fully explained by end mass;
# (c) fails 'optimal rulers are crowded at their ends' if the optimum sits inside the bulk of the longer rulers.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import *

rng = np.random.default_rng(11)
res = {}
for k in (6, 7, 8, 9, 10, 11):
    R = json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k))
    Gk = min(r[-1] for r in R)
    byN = {}
    for A in R:
        byN.setdefault(A[-1] + 1, []).append(A)
    out = {}
    for N, rs in sorted(byN.items()):
        m = max(1, int(round(N ** 0.25)))
        us = list(range(max(2, int(math.ceil(math.sqrt(N)))), min(N - 1, int(2 * N ** 0.75)) + 1))
        ustar = int(round(math.sqrt(k * N)))
        rows = []
        for A in rs:
            row = dict(A=A, em=end_mass_ratio(A, m))
            row["el_min"] = min(ledger_float(A, u)["el_over_u"] for u in us)
            L = ledger_float(A, ustar)
            row.update(edge=L["edge_sh"], lag=L["lag_sh"], int=L["int_sh"], el=L["el_over_u"], Fint=L["F_int"])
            rows.append(row)
        em = np.array([r["em"] for r in rows]); ed = np.array([r["edge"] for r in rows])
        r2 = float(np.corrcoef(em, ed)[0, 1] ** 2) if len(rows) > 2 and ed.std() > 0 and em.std() > 0 else float("nan")
        # random k-subsets with endpoints 0, N-1 fixed
        rnd = []
        for _ in range(4000):
            mid = np.sort(rng.choice(np.arange(1, N - 1), k - 2, replace=False))
            rnd.append(end_mass_ratio([0] + mid.tolist() + [N - 1], m))
        rnd = np.array(rnd)
        out[N] = dict(n=len(rows), m=m, ustar=ustar,
                      edge=(float(ed.min()), float(ed.mean()), float(ed.max())),
                      lag=(min(r["lag"] for r in rows), max(r["lag"] for r in rows)),
                      int=(min(r["int"] for r in rows), max(r["int"] for r in rows)),
                      r2_edge_vs_endmass=r2,
                      el_min_floor=min(r["el_min"] for r in rows),
                      el_min_floor_ruler=min(rows, key=lambda r: r["el_min"])["A"],
                      endmass=(float(em.min()), float(np.median(em)), float(em.max())),
                      endmass_random=(float(np.percentile(rnd, 5)), float(np.median(rnd)), float(rnd.mean()), float(np.percentile(rnd, 95))))
    res[k] = out
    print("k=%d  G=%d" % (k, Gk))
    for N, o in out.items():
        print("  N=%3d n=%5d | u*=%3d EDGE sh %.2f/%.2f/%.2f  LAG %.2f-%.2f  INT %.2f-%.2f  R2(edge~endmass)=%.2f | floor min_u (E+L)/u=%.3f | endmass m=%d min/med/max %.2f/%.2f/%.2f  random 5%%/med/mean/95%% %.2f/%.2f/%.2f/%.2f"
              % (N, o["n"], o["ustar"], *o["edge"], *o["lag"], *o["int"], o["r2_edge_vs_endmass"], o["el_min_floor"], o["m"], *o["endmass"], *o["endmass_random"]))
json.dump(res, open("/home/claude/bb/true_r1_break/brk_population_out.json", "w"), indent=0, default=str)
