# SCRIPT: R3_ARROW
# Standing eye: the pair-subtracted memory arrow (depth-1 orientation with the blind pair term removed), every set against
# 20 matched random draws AND 20 gap-shuffles. Re-checks the round-2 residue (records -0.327 against random -0.351, 11 sets).
# Derived here (closed form of the pair term, reach s = u, beta = 1): the pull readout's y = z terms equal
#     L_pair = sum over mark pairs with lag d < u of d (u - d + 1),
# because a pair (z < x) at lag d is read in exactly d windows (those holding x with z beyond the left wall) and in each the
# mark z sat in exactly u - d + 1 of the windows that built w1(x). Checked against the slow split code below.
# Triple-only orientation O3 = (R - (L - L_pair)) / (R + L - L_pair), R, L from r2_lib.feedback (depth 1).
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r1"); sys.path.insert(0, "/home/claude/bb/true_r3")
from r2_lib import feedback
from wall_lib import exact_optima, load_records, singer, bose, best_cut, dilate
from r3_moments import matched, gshuffle

def L_pair(A, u):
    A = np.asarray(sorted(A)); tot = 0
    for i in range(len(A) - 1):
        d = A[i + 1:] - A[i]; d = d[d < u]; tot += int(np.sum(d * (u - d + 1)))
    return tot

def slow_split(A, u):
    A = sorted(A); Aa = np.array(A); R = L = Ld = 0
    for x in A:
        e = x - u + 1; acc = 0; near = [y for y in A if 0 < abs(y - x) < u]; cy = {y: 0 for y in near}
        for t in range(e, x + 1):
            tp = t - 1
            for y in near:
                if tp <= y <= tp + u - 1:
                    cy[y] += 1; acc += 1
            nr = int(np.sum((Aa > t + u - 1) & (Aa - x < u))); zl = [z for z in A if z < t and x - z < u]
            R += acc * nr; L += acc * len(zl); Ld += sum(cy.get(z, 0) for z in zl)
    return R, L, Ld

def O3(A, u):
    R, L, _ = feedback(A, u, u, 1, beta=1.0)
    R, L = R[1], L[1]; Lp = L_pair(A, u)
    return (R - L) / (R + L), (R - (L - Lp)) / (R + L - Lp)

if __name__ == "__main__":
    rng = np.random.default_rng(77)
    mx = 0
    for A in ([0, 2, 7, 18, 22, 31], exact_optima()[9], exact_optima()[13]):
        for u in (6, 11, 17):
            R, L, Ld = slow_split(A, u); mx = max(mx, abs(Ld - L_pair(A, u)))
    print("closed-form pair term against slow split: max abs difference", mx)
    sets = [("optimal", k, A) for k, A in exact_optima().items() if k >= 10]
    sets += [("record", k, A) for k, L, A in load_records() if 29 <= k <= 610][::2]
    for q in (31, 61, 101):
        S, v = singer(q)
        for lam in [1] + rng.choice([l for l in range(2, v) if math.gcd(l, v) == 1], 3, replace=False).tolist():
            sets.append(("singer", q + 1, best_cut(dilate(S, v, int(lam)), v)))
    for q in (31, 61, 101):
        B, m = bose(q); sets.append(("bose", q, best_cut(B, m)))
    out = []
    for fam, k, A in sets:
        N = A[-1] + 1; u = int(round(math.sqrt(k * N)))
        o1, o3 = O3(A, u)
        row = dict(fam=fam, k=k, N=N, u=u, O1=o1, O3=o3)
        for nn, maker in (("random", matched), ("gapshuffle", gshuffle)):
            v = np.array([O3(maker(A, rng), u)[1] for _ in range(20)])
            row["null_%s_mean" % nn] = float(v.mean()); row["z_%s" % nn] = float((o3 - v.mean()) / v.std())
        out.append(row)
        sys.stdout.flush()
    json.dump(out, open("/home/claude/bb/true_r3/r3_arrow_out.json", "w"), indent=0)
    for fam in ("optimal", "record", "singer", "bose"):
        rr = [r for r in out if r["fam"] == fam]
        zr = np.array([r["z_random"] for r in rr]); zg = np.array([r["z_gapshuffle"] for r in rr])
        print("%-8s n=%3d  O1 median %+.4f | triple-only O3 median %+.4f | random-null mean %+.4f | gap-shuffle mean %+.4f | z vs random median %+.2f (z>2: %.0f%%, z<-2: %.0f%%) | z vs gap-shuffle median %+.2f (z>2: %.0f%%)" % (
            fam, len(rr), np.median([r["O1"] for r in rr]), np.median([r["O3"] for r in rr]), np.median([r["null_random_mean"] for r in rr]),
            np.median([r["null_gapshuffle_mean"] for r in rr]), np.median(zr), 100 * np.mean(zr > 2), 100 * np.mean(zr < -2), np.median(zg), 100 * np.mean(zg > 2)))
    rr = [r for r in out if r["fam"] == "record"]
    for lo, hi in ((29, 140), (141, 300), (301, 610)):
        s = [r for r in rr if lo <= r["k"] <= hi]
        if s:
            print("  records %d-%d (n=%d): O3 median %+.4f, random-null %+.4f, z median %+.2f" % (lo, hi, len(s), np.median([r["O3"] for r in s]), np.median([r["null_random_mean"] for r in s]), np.median([r["z_random"] for r in s])))
