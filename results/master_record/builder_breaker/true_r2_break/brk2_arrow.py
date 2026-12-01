# SCRIPT: BRK2_ARROW
# Attack on the -1/3 memory arrow (depth-1 orientation O_1 = (sumR - sumL)/(sumR + sumL), reach s = u).
# (a) Featureless limit: random (not Sidon) sets and lattices at growing mean count abar, against
#     the continuum value -1/3 and my Poisson-corrected prediction O_P = (1/6 - (1/3)(1+1/(2 abar))) / (1/6 + (1/3)(1+1/(2 abar))).
#     Why the correction: the pull readout counts marks beyond the LEFT wall; those same marks sat in the past windows that
#     built the residence weight w^(1), so for a Poisson set they covary (relative size 1/(2 abar)); marks beyond the RIGHT
#     wall never sat in a past window, so the push readout has no such term. The covariance is a PAIR statistic.
# (b) Population test: every enumerated Golomb ruler with 8 and 9 marks (break round 1 files, all lengths G(k)..G(k)+8),
#     O_1 against ruler length (quality) and against end features; R^2 of a linear fit on the end/ledger features.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2")
from r2_lib import feedback, random_matched

def O1(A, u):
    R, L, _ = feedback(A, u, u, 1, beta=1.0)
    return (R[1] - L[1]) / (R[1] + L[1])

def OP(ab):
    l = (1 / 3) * (1 + 1 / (2 * ab)); return (1 / 6 - l) / (1 / 6 + l)

rng = np.random.default_rng(3)
res = {"featureless": [], "population": {}}
print("(a) featureless sets: abar, O_1 measured, -1/3, Poisson-corrected prediction")
for kind in ("random", "lattice", "jittered"):
    for (N, k, u) in ((4000, 400, 20), (4000, 400, 50), (8000, 400, 200), (8000, 800, 250), (20000, 1000, 600)):
        if kind == "random":
            A = sorted(rng.choice(N, k, replace=False).tolist())
        elif kind == "lattice":
            g = N // k; A = [i * g for i in range(k)]
        else:
            g = N // k; A = sorted({i * g + int(rng.integers(0, g)) for i in range(k)})
        A = [x - A[0] for x in A]; Nn = A[-1] + 1; ab = len(A) * u / (Nn + u - 1)
        o = O1(A, u)
        res["featureless"].append(dict(kind=kind, N=Nn, k=len(A), u=u, abar=ab, O1=o, OP=OP(ab)))
        print("  %-9s N=%6d k=%4d u=%4d abar=%6.2f  O_1=%+.4f   -1/3   O_P=%+.4f" % (kind, Nn, len(A), u, ab, o, OP(ab)))

print("\n(b) populations")
for kk in (8, 9):
    R = json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % kk))
    idx = rng.choice(len(R), min(1200, len(R)), replace=False)
    rows = []
    for i in idx:
        A = R[i]; N = A[-1] + 1; u = int(round(math.sqrt(kk * N)))
        o = O1(A, u); ab = kk * u / (N + u - 1)
        g1, g2 = A[1] - A[0], A[-1] - A[-2]
        em = (A[1] + A[2] + (A[-1] - A[-2]) + (A[-1] - A[-3])) / (A[-1] / (kk - 1) * 6)   # end mass m=2 over uniform
        Arand = random_matched(A, rng); orand = O1(Arand, u)
        rows.append([o, N, u, ab, g1 + g2, abs(g1 - g2), em, OP(ab), orand])
    X = np.array(rows)
    o = X[:, 0]
    feats = np.column_stack([np.ones(len(X)), X[:, 1], X[:, 3], X[:, 4], X[:, 5], X[:, 6]])
    coef, *_ = np.linalg.lstsq(feats, o, rcond=None); pred = feats @ coef
    r2 = 1 - np.sum((o - pred) ** 2) / np.sum((o - o.mean()) ** 2)
    corrN = np.corrcoef(o, X[:, 1])[0, 1]
    dev = o - X[:, 7]
    out = dict(k=kk, n=len(X), O1_median=float(np.median(o)), O1_range=[float(o.min()), float(o.max())],
               random_median=float(np.median(X[:, 8])), corr_O1_length=float(corrN), R2_end_features=float(r2),
               dev_from_OP_median=float(np.median(dev)), dev_sd=float(dev.std()))
    # within a fixed length: spread of O_1 that the end features leave unexplained
    res["population"][kk] = out
    print("  k=%d n=%d  O_1 median %+.3f [%+.3f, %+.3f]; matched random median %+.3f; corr(O_1, length) %+.3f; "
          "R^2 on (N, abar, end gaps, |gap asym|, end mass) = %.3f; median O_1 - O_P %+.3f (sd %.3f)" %
          (kk, len(X), out["O1_median"], *out["O1_range"], out["random_median"], corrN, r2, out["dev_from_OP_median"], out["dev_sd"]))
json.dump(res, open("/home/claude/bb/true_r2_break/brk2_arrow_out.json", "w"), indent=1)
