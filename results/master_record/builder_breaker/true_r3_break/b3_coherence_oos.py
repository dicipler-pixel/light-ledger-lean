# SCRIPT: B3_COHERENCE_OOS
# Out-of-sample check of the one candidate signal the widened Bargmann scan produced (records' phase coherence at
# u = 2N^(3/4), quadratic chirp x0.5, sigma = u/6, below every null). The configuration was picked as the largest of 360
# readings, so it must be re-tested on records NEVER used in the scan or the follow-up: every record with 401..1000 marks
# (every 3rd), against 6 matched random, 6 gap-shuffles and 6 matched-F jittered lattices each.
# Breaks the candidate if the sign is not consistent (most sets on the negative side) on these fresh records.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r3_break"); sys.path.insert(0, "/home/claude/bb/true_r3"); sys.path.insert(0, "/home/claude/bb/true_r1_break")
import b3_followup as F
from brk_lib import load_records
rec = load_records()
ks = [k for k in sorted(rec) if 401 <= k <= 1000][::3]
z = {"random": [], "gapshuffle": [], "lattice": []}
for k in ks:
    A = rec[k]; N = A[-1] + 1; u = min(N - 1, int(round(2 * N ** .75)))
    ts = np.arange(-(u - 1), N, max(1, (N + u) // 150))
    o = F.coh(A, u, ts)
    for nn, Bs in (("random", [F.matched(A, F.rng) for _ in range(6)]), ("gapshuffle", [F.gshuffle(A, F.rng) for _ in range(6)]), ("lattice", F.jl_matched(A, u, 6))):
        v = np.array([F.coh(B, u, ts) for B in Bs]); z[nn].append((o - v.mean()) / v.std())
    print("k=%d coherence %.4f  z: random %+.2f gapshuffle %+.2f lattice %+.2f" % (k, o, z["random"][-1], z["gapshuffle"][-1], z["lattice"][-1]), flush=True)
for nn, v in z.items():
    v = np.array(v); print("%-10s median z %+.2f, above 0 in %d of %d" % (nn, np.median(v), (v > 0).sum(), len(v)))
