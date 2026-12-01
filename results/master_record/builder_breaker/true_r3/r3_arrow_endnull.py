# SCRIPT: R3_ARROW_ENDNULL
# Third null for the arrow residue: keep the first 3 and last 3 consecutive gaps where they are (the ends, which records
# crowd) and shuffle only the interior gaps. If records still sit above this null, the residue lives in the interior
# arrangement of gaps, not at the ends.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r1"); sys.path.insert(0, "/home/claude/bb/true_r3")
from r3_arrow import O3
from wall_lib import load_records, exact_optima
from math import comb
def endkeep(A, rng, m=3):
    g = np.diff(A); mid = rng.permutation(g[m:-m]); g2 = np.concatenate([g[:m], mid, g[-m:]])
    return np.concatenate([[0], np.cumsum(g2)]).tolist()
rng = np.random.default_rng(13)
sets = [("optimal", A) for k, A in exact_optima().items() if k >= 12] + [("record", A) for k, L, A in load_records() if 29 <= k <= 610][::2]
res = {}
for fam, A in sets:
    k = len(A); N = A[-1] + 1; u = int(round(math.sqrt(k * N)))
    o = O3(A, u)[1]; v = np.array([O3(endkeep(A, rng), u)[1] for _ in range(20)])
    res.setdefault(fam, []).append((o - v.mean()) / v.std())
for fam, z in res.items():
    z = np.array(z); n = len(z); pos = int((z > 0).sum()); p = sum(comb(n, j) for j in range(pos, n + 1)) / 2 ** n
    print("%-8s end-keeping interior gap shuffle: z median %+.2f, z>0 in %d of %d (sign-test p = %.2g), z>2 in %d" % (fam, np.median(z), pos, n, p, int((z > 2).sum())))
json.dump({f: list(map(float, z)) for f, z in res.items()}, open("/home/claude/bb/true_r3/r3_arrow_endnull_out.json", "w"))
