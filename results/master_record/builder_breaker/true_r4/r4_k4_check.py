# SCRIPT: R4_K4_CHECK
# Follow-up on the two eyes that kept a sign against the Sidon-preserving matched-F null (K4 at N^(3/4) and Bargmann
# coherence at 2N^(3/4)): across EVERY image of four families, Spearman with c and partial correlation given F; and the
# mechanical check (matched random, non-Sidon sets with each image's k and N: does the eye still track c(N)?).
# Breaks the candidate if the matched-random sets reproduce the same correlation with c (then it is N, not structure).
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r4"); sys.path.insert(0, "/home/claude/bb/true_r3_break")
from r4_lib import *
import b3_followup as BF

rng = np.random.default_rng(77)


def sp(x, y):
    return float(np.corrcoef(np.argsort(np.argsort(x)), np.argsort(np.argsort(y)))[0, 1])


def partial(y, x, z):
    Z = np.column_stack([np.ones(len(y)), z])
    ry = y - Z @ np.linalg.lstsq(Z, y, rcond=None)[0]; rx = x - Z @ np.linalg.lstsq(Z, x, rcond=None)[0]
    return float(np.corrcoef(rx, ry)[0, 1])


def k4(A):
    return readings(A, int(round((A[-1] + 1) ** .75)))["K4"]


def coh(A):
    N = A[-1] + 1; u = min(N - 1, int(round(2 * N ** .75))); ts = np.arange(-(u - 1), N, max(1, (N + u) // 120))
    return BF.coh(A, u, ts)


for kind, p, j, step in (("singer", 41, 1, 2), ("singer", 47, 0, 3), ("bose", 41, 1, 1), ("bose", 43, 2, 1)):
    ims, v = images(kind, p); n = len(ims[0][1])
    S = [shortest_k_window(D, v, n - j) for lam, D in ims[::step]]
    c = np.array([cval(A) for A in S]); F = np.array([fano_at(A, ustar(A)) for A in S])
    for nm, f in (("K4", k4), ("coherence", coh)):
        e = np.array([f(A) for A in S]); er = np.array([f(matched(A, rng)) for A in S])
        print("%-6s %d j=%d n=%3d %-9s Spearman(eye, c) %+.3f  partial given F %+.3f | matched random sets: Spearman(eye, c) %+.3f"
              % (kind, p, j, len(S), nm, sp(e, c), partial(c, e, F), sp(er, c)), flush=True)
