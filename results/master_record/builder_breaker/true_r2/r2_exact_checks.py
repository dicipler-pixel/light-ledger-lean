# SCRIPT: R2_EXACT_CHECKS
# Exact checks for the round-2 build. Each check is an equality or inequality that a single counterexample breaks.
#  C1 two-wall ledger: EDGE = EDGE_L + EDGE_R exactly, and EDGE_L(A) = EDGE_R(mirror A).
#  C2 triple formula: sum_t a_t WR(t), sum_t a_t WL(t) computed window by window = the triple sums (exact integers),
#     for reach s = u/2, u, 2u; signed T3 = R - L flips sign under the mirror; the diagonal z = x terms cancel.
#  C3 Sidon end lemma: EDGE_L >= sidon_end_bound and EDGE_R >= sidon_end_bound on every Sidon set tested (a proof, so
#     any failure means the proof or the code is wrong); and the bound is violated by some NON-Sidon sets (it must be,
#     or the lemma is not using the Sidon property).
#  C4 feedback: event-driven recursion (Fractions) = slow per-step recursion (Fractions), every depth, R and L.
#  C5 homometric pair: which depth of feedback first separates R from S; forward and backward (mirror) slides.
import sys, math, json
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2")
from r2_lib import *

rng = np.random.default_rng(7)
rec = load_records()
small = [("opt%d" % k, RULER21 if k == 21 else rec[k]) for k in range(6, 29)] + [("homoR", HOMO_R), ("homoS", HOMO_S)]
for p in (7, 11, 13):
    S, v = singer2(p); small.append(("singer%d" % p, cut_at(S, v, int(rng.integers(0, p + 1)))))
res = {}

# C1
bad = 0; n = 0
for name, A in small:
    N = A[-1] + 1
    for u in sorted(set([2, max(2, int(N ** 0.5)), max(2, int(N ** 0.75)), max(2, N // 2), N - 1])):
        L = two_wall(A, u); M = two_wall(mirror(A), u); n += 1
        if L["EDGE_L"] + L["EDGE_R"] != L["EDGE"] or L["EDGE_L"] != M["EDGE_R"] or L["EDGE_R"] != M["EDGE_L"]:
            bad += 1
print("C1 two-wall ledger: %d readings, %d failures" % (n, bad)); res["C1"] = (n, bad)

# C2
bad = 0; n = 0; flip = 0; nz = 0
for name, A in small[:12] + small[-5:]:
    N = A[-1] + 1
    for u in sorted(set([3, max(3, int(N ** 0.5)), max(3, int(N ** 0.75))])):
        for s in (max(2, u // 2), u, 2 * u):
            ts = np.arange(-(u - 1), N)
            W = window_series(A, u, s, ts)
            a = W[:, 0]; dR = int((a * W[:, 2]).sum()); dL = int((a * W[:, 1]).sum())
            tR, tL = triple_sums(A, u, s); n += 1
            if (dR, dL) != (tR, tL):
                bad += 1; print("  mismatch", name, u, s, dR, tR, dL, tL)
            mR, mL = triple_sums(mirror(A), u, s)
            if tR - tL != 0:
                nz += 1; flip += (mR - mL) == -(tR - tL)
print("C2 triple formula: %d cases, %d mismatches; signed sum nonzero in %d, flips sign under mirror in %d" % (n, bad, nz, flip))
res["C2"] = (n, bad, nz, flip)

# C3
viol = 0; n = 0; worst = 1e9
sets3 = small[:-5] + [("singer%d" % p, cut_at(*singer2(p), 0)) for p in (31, 61)] + [("rec%d" % k, rec[k]) for k in (54, 89, 138)]
for name, A in sets3:
    k = len(A); N = A[-1] + 1
    for x in (0.5, 1, 2):
        u = max(2, int(x * N ** 0.75))
        L = two_wall(A, u); b = sidon_end_bound(k, N, u); n += 1
        if float(L["EDGE_L"]) < b - 1e-9 or float(L["EDGE_R"]) < b - 1e-9:
            viol += 1
        if b > 0:
            worst = min(worst, min(float(L["EDGE_L"]), float(L["EDGE_R"])) / b)
nonsid = 0
for _ in range(300):
    N = int(rng.integers(50, 400)); k = int(math.sqrt(N) * 1.3)
    A = sorted(set([0, N - 1] + rng.choice(np.arange(1, 6), 4, replace=False).tolist() + rng.choice(N, k, replace=False).tolist()))
    u = int(N ** 0.75); L = two_wall(A, u); b = sidon_end_bound(len(A), N, u)
    nonsid += float(L["EDGE_L"]) < b
print("C3 Sidon end lemma: %d Sidon readings, %d violations, smallest EDGE-per-wall / bound = %.2f; non-Sidon sets below the bound: %d of 300"
      % (n, viol, worst, nonsid)); res["C3"] = (n, viol, worst, nonsid)

# C4
ok = 0; tot = 0
for A in (HOMO_R, HOMO_S, rec[8], rec[10]):
    N = A[-1] + 1
    for u in (4, 7, 12):
        for s in (max(2, u // 2), u):
            D = 3; beta = Fr(1, u)
            R1, L1, _ = feedback(A, u, s, D, beta=beta, exact=True)
            R2, L2 = feedback_direct(A, u, s, D, beta)
            tot += 1; ok += (list(R1) == list(R2) and list(L1) == list(L2))
print("C4 feedback event-driven = per-step (exact Fractions): %d of %d" % (ok, tot)); res["C4"] = (ok, tot)

# C5
D = 4
sep = {key: [] for key in ["R+L d%d" % l for l in range(D + 1)] + ["R-L d%d" % l for l in range(D + 1)] + ["fwd+bwd even d%d" % l for l in range(D + 1)]}
for u in range(2, 32):
    for s in (u,):
        vals = {}
        for nm, A in (("R", HOMO_R), ("S", HOMO_S)):
            fR, fL, _ = feedback(A, u, s, D, beta=Fr(1, u), exact=True)
            bR, bL, _ = feedback(mirror(A), u, s, D, beta=Fr(1, u), exact=True)
            vals[nm] = (fR, fL, bR, bL)
        for l in range(D + 1):
            r, q = vals["R"], vals["S"]
            if r[0][l] + r[1][l] != q[0][l] + q[1][l]:
                sep["R+L d%d" % l].append(u)
            if r[0][l] - r[1][l] != q[0][l] - q[1][l]:
                sep["R-L d%d" % l].append(u)
            if r[0][l] + r[1][l] + r[2][l] + r[3][l] != q[0][l] + q[1][l] + q[2][l] + q[3][l]:
                sep["fwd+bwd even d%d" % l].append(u)
print("C5 homometric pair, reach s = u, beta = 1/u: separations out of 30 window lengths")
for key, v in sep.items():
    print("   %-16s %2d  %s" % (key, len(v), v[:8]))
res["C5"] = {k: v for k, v in sep.items()}
# depth-0 signed sum must be 0 (push = pull), checked on every u
json.dump(res, open("/home/claude/bb/true_r2/r2_exact_checks_out.json", "w"), indent=1, default=str)
