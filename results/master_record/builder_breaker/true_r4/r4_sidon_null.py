# SCRIPT: R4_SIDON_NULL
# (2) The Sidon-preserving matched-regularity null, applied to every eye that showed a shift in round 3.
# Target sets: the best image (shortest window) of each of the 27 (construction, g, j) families of r4_arrow_scan (these are
# the Rokicki-Dogon-type rulers), and the exact optima with 8..11 marks. Null for each target: the 12 Sidon sets of the
# same k from its own pool (the other images of the same family; for optima, all enumerated rulers of that k) whose
# interior Fano factor at their own u* is closest to the target's.
# Eyes: O3 (arrow), the signed-books share (u = N^(3/4), reach 2u), Bargmann phase coherence (u = 2N^(3/4), quadratic chirp
# x0.5, sigma = u/6), and the raw order-4 closure K4 at N^(3/4).
# Breaks a round-3 signal if its z against this null is centred on 0: then it was pair-level (Sidon versus non-Sidon), not
# a property of the extremal set beyond its regularity.
# Also (mechanical check for the arrow): is O3's correlation with c produced by N itself? For one family, matched random
# (non-Sidon) sets with the same k and N as every image: Spearman(O3_random, c(N)) must be ~0.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r4"); sys.path.insert(0, "/home/claude/bb/true_r3_break")
from r4_lib import *
from r2_lib import window_series
import b3_followup as BF

rng = np.random.default_rng(44)


def books(A):
    N = A[-1] + 1; u = int(round(N ** .75)); ts = np.arange(-(u - 1), N, max(1, (N + u) // 150))
    W = window_series(A, u, 2 * u, ts, books=True); Em, Ep = W[:, 3].sum(), W[:, 4].sum()
    return (Em - Ep) / (Em + Ep)


def coh(A):
    N = A[-1] + 1; u = min(N - 1, int(round(2 * N ** .75))); ts = np.arange(-(u - 1), N, max(1, (N + u) // 150))
    return BF.coh(A, u, ts)


def o3(A):
    return O3(A, ustar(A))[1]


def k4(A):
    return readings(A, int(round((A[-1] + 1) ** .75)))["K4"]


EYES = {"O3": o3, "books": books, "coherence": coh, "K4": k4}
R = json.load(open("/home/claude/bb/true_r4/r4_arrow_scan_0.json")) + json.load(open("/home/claude/bb/true_r4/r4_arrow_scan_1.json"))
fams = sorted(set((r["kind"], r["p"], r["j"]) for r in R))
res = {e: {"construction": [], "optimal": []} for e in EYES}
for kind, p, j in fams:
    ims, v = images(kind, p); n = len(ims[0][1])
    pool = [shortest_k_window(D, v, n - j) for lam, D in ims]
    cs = [cval(A) for A in pool]
    tgt = pool[int(np.argmax(cs))]
    nul = sidon_matched(tgt, pool, 12)
    for e, f in EYES.items():
        o = f(tgt); vv = np.array([f(B) for B in nul])
        res[e]["construction"].append(float((o - vv.mean()) / vv.std()) if vv.std() > 0 else 0.0)
    print(kind, p, j, " ".join("%s %+.2f" % (e, res[e]["construction"][-1]) for e in EYES), flush=True)
rec = load_records()
for k in (8, 9, 10, 11):
    pool = json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k))
    tgt = rec[k]; nul = sidon_matched(tgt, pool, 12)
    for e, f in EYES.items():
        o = f(tgt); vv = np.array([f(B) for B in nul])
        res[e]["optimal"].append(float((o - vv.mean()) / vv.std()) if vv.std() > 0 else 0.0)
    print("optimal", k, " ".join("%s %+.2f" % (e, res[e]["optimal"][-1]) for e in EYES), flush=True)
print("\nSidon-preserving matched-F null: median z (above 0)")
for e in EYES:
    for grp in ("construction", "optimal"):
        z = np.array(res[e][grp]); print("   %-10s %-12s n=%2d median z %+.2f  above 0 in %d" % (e, grp, len(z), np.median(z), (z > 0).sum()))
# mechanical check
ims, v = images("singer", 41); n = len(ims[0][1])
cs = []; orand = []
for lam, D in ims[::3]:
    A = shortest_k_window(D, v, n - 1); cs.append(cval(A)); orand.append(o3(matched(A, rng)))
rx = np.argsort(np.argsort(orand)); ry = np.argsort(np.argsort(cs))
print("mechanical check (Singer 41, j=1, %d images): Spearman(O3 of matched RANDOM sets, c of the image) = %+.3f" % (len(cs), np.corrcoef(rx, ry)[0, 1]))
json.dump(res, open("/home/claude/bb/true_r4/r4_sidon_null_out.json", "w"), indent=0)
