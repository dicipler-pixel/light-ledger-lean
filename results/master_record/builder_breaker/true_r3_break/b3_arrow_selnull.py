# SCRIPT: B3_ARROW_SELNULL
# The opposite of the construction trace: is the arrow fingerprint produced by EXTREME shortest-window selection itself,
# whatever the set? Same selection as Rokicki-Dogon (shortest window of k consecutive points over many cyclic sets), but
# on uniformly random (g+1)-subsets of Z_v (not Sidon), as many sets as Singer has multipliers (capped at 3000).
# If the selected random windows show the same positive z as RD-best Singer windows, the fingerprint is the selection,
# not the Sidon structure; if they do not, the Singer structure plus selection is needed.
import sys, math, json
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r3_break"); sys.path.insert(0, "/home/claude/bb/true_r3"); sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r1")
from b3_arrow import zscore
from r3_moments import matched
rng = np.random.default_rng(4242)
zs = []
for g in (29, 31, 37, 41, 43, 47, 53, 59, 61):
    v = g * g + g + 1; n = g + 1
    M = min(3000, sum(1 for l in range(1, v) if math.gcd(l, v) == 1))
    for j in (0, 1, 2):
        kp = g + 1 - j; best = None
        for _ in range(M):
            D = np.sort(rng.choice(v, n, replace=False)); D2 = np.concatenate([D, D + v])
            sp = D2[kp - 1:kp - 1 + n] - D2[:n]; i0 = int(np.argmin(sp))
            if best is None or sp[i0] < best[0]:
                best = (int(sp[i0]), (D2[i0:i0 + kp] - D2[i0]).tolist())
        A = best[1]; z, o = zscore(A, lambda B: matched(B, rng)); zs.append(z)
        print("g=%2d k=%2d selected random window: length %5d c=%.2f z vs random %+.2f" % (g, kp, best[0], (kp - math.sqrt(best[0] + 1)) / (best[0] + 1) ** 0.25, z), flush=True)
zs = np.array(zs); print("extreme-selection null (random cyclic sets): median z %+.2f, z>0 in %d of %d" % (np.median(zs), (zs > 0).sum(), len(zs)))
