# SCRIPT: BRK_CONJ2_SMALL
# Conjecture 2 on whole ruler populations: where (which u) the floor of (EDGE+LAG)/u sits, and the floor at the
# Erdos-Turan window u* = sqrt(kN) and at N^(3/4), for the optimum versus every ruler of the same k (any length up to G+extra).
# Also the excess constant c = (k - sqrt N)/N^(1/4) of the ruler that attains the floor (Conjecture 2 is only needed for large c).
# Fails Conjecture-2-as-stated (finite reading) if rulers with large c reach (EDGE+LAG)/u near 0 at u >> sqrt(N).
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import *
for k in (6, 7, 8, 9, 10, 11):
    R = json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k))
    Gk = min(r[-1] for r in R)
    best = {}
    for A in R:
        N = A[-1] + 1; c = (k - math.sqrt(N)) / N ** 0.25
        for lab, u in (("sqrtN", int(math.ceil(math.sqrt(N)))), ("N^3/4", int(round(N ** 0.75))), ("u*", int(round(math.sqrt(k * N)))), ("2N^3/4", min(N - 1, int(round(2 * N ** 0.75))))):
            v = ledger_float(A, u)["el_over_u"]
            key = (lab, A[-1] == Gk)
            if key not in best or v < best[key][0]:
                best[key] = (v, c, A[-1], u)
    print("k=%d" % k, "  ".join("%s %s: %.3f (c=%.2f, L=%d, u=%d)" % (lab, "OPT" if o else "all", *best[(lab, o)]) for lab in ("sqrtN", "N^3/4", "u*", "2N^3/4") for o in (True, False)))
