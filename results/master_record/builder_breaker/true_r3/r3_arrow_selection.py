# SCRIPT: R3_ARROW_SELECTION
# Is the records' arrow residue (triple-only O3 above its random null) Sidon-specific, or the shortest-window selection that
# makes record rulers? Sign test on r3_arrow_out.json, then O3 z-scores for SHORTEST windows of Singer dilates (same selection
# as the records) and RANDOM windows of the same cyclic sets, 20 matched random draws each.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r1"); sys.path.insert(0, "/home/claude/bb/true_r3")
from r3_arrow import O3
from r3_moments import matched
from r2_lib import shortest_window, random_window
from wall_lib import singer, dilate
from math import comb
R = json.load(open("/home/claude/bb/true_r3/r3_arrow_out.json"))
for fam in ("optimal", "record", "singer"):
    z = np.array([r["z_random"] for r in R if r["fam"] == fam]); n = len(z); pos = int((z > 0).sum())
    p = sum(comb(n, j) for j in range(pos, n + 1)) / 2 ** n
    print("%-8s z>0 in %d of %d sets; one-sided sign-test p = %.2g" % (fam, pos, n, p))
rng = np.random.default_rng(91)
for kind in ("shortest", "random"):
    zs = []; o3s = []
    for q in (31, 61, 101):
        S, v = singer(q)
        for lam in rng.choice([l for l in range(2, v) if math.gcd(l, v) == 1], 5, replace=False):
            D = sorted(int(lam) * x % v for x in S); kp = int(0.8 * len(D))
            A = shortest_window(D, v, kp)[0] if kind == "shortest" else random_window(D, v, kp, rng)
            N = A[-1] + 1; u = int(round(math.sqrt(kp * N)))
            o = O3(A, u)[1]; nv = np.array([O3(matched(A, rng), u)[1] for _ in range(20)])
            zs.append((o - nv.mean()) / nv.std()); o3s.append(o)
    zs = np.array(zs)
    print("%-8s windows of Singer dilates (n=%d): O3 median %+.4f, z vs random median %+.2f, z>0 in %d" % (kind, len(zs), np.median(o3s), np.median(zs), int((zs > 0).sum())))
