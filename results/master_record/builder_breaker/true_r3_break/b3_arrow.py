# SCRIPT: B3_ARROW
# Attack on the round-3 arrow fingerprint (triple-only depth-1 orientation O3 of record rulers sits ~1 sd above its nulls).
# Written before running - what would break the claim "the fingerprint lives in the interior ARRANGEMENT of gaps, specific
# to the record constructions":
#  (A) LOCAL-ORDER nulls. If O3 of records sits INSIDE the null that keeps the gap sequence up to a shuffle within blocks of
#      b consecutive gaps (b = 5, 10), the fingerprint is short-range gap order (local), not long-range arrangement.
#      If it sits inside the null that permutes whole blocks (keeping order within each block), it is local order only.
#  (B) CONSTRUCTION TRACE. Rokicki-Dogon records are the SHORTEST window of k consecutive marks over ALL multipliers of a
#      Singer (pp) or Bose (ap) modular ruler with prime power g slightly above k (the record file metadata: 29 from pp 29,
#      606 from pp 613, 1312 from pp 1321, 2046 from pp 2048). The round-3 selection null used 0.8k marks from ONE random
#      multiplier: a different selection. Here: for prime g, k = g+1-j (j = 0..8), the best window over all multipliers
#      ("RD-best"), the best window of one random multiplier ("one-multiplier"), and a random window. If RD-best shows the
#      fingerprint and the one-multiplier windows do not, the fingerprint is the global selection (shortness), i.e. tied to
#      ruler quality; if neither does, the records' fingerprint comes from something else (prime powers, Bose).
# O3 is the builder's (r3_arrow.O3, depth 1, reach u, beta = 1, closed-form pair term removed), u = sqrt(kN).
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r1"); sys.path.insert(0, "/home/claude/bb/true_r3")
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from r3_arrow import O3
from r3_moments import matched, gshuffle
from brk_lib import load_records, singer2, sidon

rng = np.random.default_rng(303)
NDRAW = 12


def from_gaps(g):
    return np.concatenate([[0], np.cumsum(g)]).astype(int).tolist()


def within_block(A, b):
    g = np.diff(A).copy()
    for s in range(0, len(g), b):
        g[s:s + b] = rng.permutation(g[s:s + b])
    return from_gaps(g)


def block_perm(A, b):
    g = np.diff(A); blocks = [g[s:s + b] for s in range(0, len(g), b)]
    order = rng.permutation(len(blocks))
    return from_gaps(np.concatenate([blocks[i] for i in order]))


def endkeep(A, m=3):
    g = np.diff(A); mid = rng.permutation(g[m:-m])
    return from_gaps(np.concatenate([g[:m], mid, g[-m:]]))


def zscore(A, maker):
    N = A[-1] + 1; k = len(A); u = int(round(math.sqrt(k * N)))
    o = O3(A, u)[1]
    v = np.array([O3(maker(A), u)[1] for _ in range(NDRAW)])
    return float((o - v.mean()) / v.std()), float(o)


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "AB"
    out = {"A": {}, "B": {}}
    rec = load_records()
    recs = [k for k in sorted(rec) if 29 <= k <= 610][::6]
    nulls = {"random": lambda A: matched(A, rng), "gapshuffle": lambda A: gshuffle(A, rng),
             "within5": lambda A: within_block(A, 5), "within10": lambda A: within_block(A, 10),
             "blockperm5": lambda A: block_perm(A, 5), "blockperm10": lambda A: block_perm(A, 10), "endkeep3": lambda A: endkeep(A)}
    print("(A) local-order nulls on %d records (29..610 marks, every 4th), %d draws each; median z and sets above" % (len(recs), NDRAW))
    for nn, mk in (nulls.items() if "A" in part else []):
        zs = [zscore(rec[k], mk)[0] for k in recs]
        zs = np.array(zs); out["A"][nn] = zs.tolist()
        print("   %-12s median z %+.2f   z>0 in %2d of %d   z>2 in %d" % (nn, np.median(zs), (zs > 0).sum(), len(zs), (zs > 2).sum()), flush=True)

    print("\n(B) construction trace: Singer prime g, k = g+1-j; RD-best = shortest k-window over all multipliers")
    rows = []
    for g in ((29, 31, 37, 41, 43, 47, 53, 59, 61) if "B" in part else ()):
        S, v = singer2(g)
        units = [l for l in range(1, v) if math.gcd(l, v) == 1]
        dil = [np.array(sorted(l * x % v for x in S)) for l in units]
        for j in (0, 1, 2, 4, 8):
            kp = g + 1 - j
            best = None; spans_all = []
            for D in dil:
                D2 = np.concatenate([D, D + v]); n = len(D)
                sp = D2[kp - 1:kp - 1 + n] - D2[:n]; i0 = int(np.argmin(sp)); spans_all.append(int(sp[i0]))
                if best is None or sp[i0] < best[0]:
                    best = (int(sp[i0]), (D2[i0:i0 + kp] - D2[i0]).tolist())
            A_best = best[1]
            D = dil[int(rng.integers(0, len(dil)))]; D2 = np.concatenate([D, D + v]); n = len(D)
            sp = D2[kp - 1:kp - 1 + n] - D2[:n]; i0 = int(np.argmin(sp)); A_one = (D2[i0:i0 + kp] - D2[i0]).tolist()
            i1 = int(rng.integers(0, n)); A_rw = (D2[i1:i1 + kp] - D2[i1]).tolist()
            row = dict(g=g, j=j, k=kp, L_best=best[0], L_record=(rec[kp][-1] if kp in rec else None),
                       L_median_multiplier=float(np.median(spans_all)))
            for lab, A in (("RDbest", A_best), ("onemult", A_one), ("randwin", A_rw)):
                assert sidon(A)
                z, o = zscore(A, lambda B: matched(B, rng)); row["z_" + lab] = z
                row["c_" + lab] = (len(A) - math.sqrt(A[-1] + 1)) / (A[-1] + 1) ** 0.25
            rows.append(row)
            print("   g=%2d k=%2d  L_best=%5d (record file %s)  c: best %.2f one %.2f | z vs random: RD-best %+.2f  one-multiplier %+.2f  random window %+.2f"
                  % (g, kp, best[0], row["L_record"], row["c_RDbest"], row["c_onemult"], row["z_RDbest"], row["z_onemult"], row["z_randwin"]), flush=True)
    out["B"] = rows
    for lab in (("RDbest", "onemult", "randwin") if rows else ()):
        z = np.array([r["z_" + lab] for r in rows])
        print("   %-8s n=%d median z %+.2f, z>0 in %d" % (lab, len(z), np.median(z), (z > 0).sum()))
    if rows:
        zb = np.array([r["z_RDbest"] for r in rows]); cb = np.array([r["c_RDbest"] for r in rows])
        print("   corr(z, c) over RD-best rulers: %+.2f" % np.corrcoef(zb, cb)[0, 1])
    json.dump(out, open("/home/claude/bb/true_r3_break/b3_arrow_out_%s.json" % part, "w"), indent=0)
