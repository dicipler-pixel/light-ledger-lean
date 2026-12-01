# SCRIPT: BRK_SINGER_FAMILY
# Two attacks on the Singer family (cyclic perfect difference sets, every multiplier class, many cut positions):
# (1) Conjecture 2 floor: min over the family of (EDGE+LAG)/u at u = 1/4, 1/2, 1 x N^(3/4) and u* = sqrt(kN), per q.
#     If the minimum falls steadily with q, the outer wall CAN be emptied in this family (Conjecture 2 at risk).
# (2) End crowding selection null: END MASS / uniform (m = round(N^(1/4))) for
#       (a) a random cut (start at a uniformly random mark), (b) the cut at the largest gap (how the builder made its Singer rulers),
#       (c) SHORTEST window holding k' = round(0.8 (q+1)) consecutive marks (how record rulers are selected), versus
#       (d) a random window holding k' consecutive marks.
#     If (c) is crowded and (d) is not, end crowding is produced by the shortest-window selection itself.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import *

rng = np.random.default_rng(5)
res = {}
for p in (31, 61, 101):
    S, v = singer2(p)
    units = [l for l in range(1, v) if math.gcd(l, v) == 1]
    rng.shuffle(units)
    units = units[:400]
    floor = {}
    em = {"random_cut": [], "largest_gap_cut": [], "shortest_kprime_window": [], "random_kprime_window": []}
    kp = int(round(0.8 * (p + 1)))
    for lam in units:
        D = sorted(lam * x % v for x in S)
        g = gaps(D, v)
        cuts = [int(np.argmax(g))] + [int(i) for i in rng.choice(len(D), 3, replace=False)]
        for ci, gi in enumerate(cuts):
            A = cut_at(D, v, gi)
            k = len(A); N = A[-1] + 1
            m = max(1, int(round(N ** 0.25)))
            em["largest_gap_cut" if ci == 0 else "random_cut"].append(end_mass_ratio(A, m))
            r = lag_mult(A, int(2 * N ** 0.75) + 2)
            for lab, u in (("0.25N^3/4", int(round(0.25 * N ** 0.75))), ("0.5N^3/4", int(round(0.5 * N ** 0.75))), ("N^3/4", int(round(N ** 0.75))), ("u*", int(round(math.sqrt(k * N))))):
                L = ledger_float(A, u, r)
                c = (k - math.sqrt(N)) / N ** 0.25
                if lab not in floor or L["el_over_u"] < floor[lab][0]:
                    floor[lab] = (L["el_over_u"], c, lam, gi, k, N)
        # k'-mark windows (cyclic, unwrapped by doubling)
        D2 = np.array(D + [x + v for x in D])
        spans = D2[kp - 1:kp - 1 + len(D)] - D2[:len(D)]
        i0 = int(np.argmin(spans))
        Wm = (D2[i0:i0 + kp] - D2[i0]).tolist()
        em["shortest_kprime_window"].append(end_mass_ratio(Wm, max(1, int(round((Wm[-1] + 1) ** 0.25)))))
        i1 = int(rng.integers(0, len(D)))
        Wr = (D2[i1:i1 + kp] - D2[i1]).tolist()
        em["random_kprime_window"].append(end_mass_ratio(Wr, max(1, int(round((Wr[-1] + 1) ** 0.25)))))
    summ = {kk: dict(n=len(x), p5=float(np.percentile(x, 5)), median=float(np.median(x)), mean=float(np.mean(x)), p95=float(np.percentile(x, 95))) for kk, x in em.items()}
    res[p] = dict(floor={kk: list(map(float, vv)) for kk, vv in floor.items()}, endmass=summ)
    print("q=%d v=%d, %d dilates x 4 cuts" % (p, v, len(units)))
    for lab, f in floor.items():
        print("   floor (EDGE+LAG)/u at %-10s = %.3f  (c=%.2f, lambda=%d, k=%d, N=%d)" % (lab, f[0], f[1], f[2], f[4], f[5]))
    for kk, s in summ.items():
        print("   END MASS/uniform %-24s n=%4d  5%%=%.2f median=%.2f mean=%.2f 95%%=%.2f" % (kk, s["n"], s["p5"], s["median"], s["mean"], s["p95"]))
json.dump(res, open("/home/claude/bb/true_r1_break/brk_singer_family_out.json", "w"), indent=1)
