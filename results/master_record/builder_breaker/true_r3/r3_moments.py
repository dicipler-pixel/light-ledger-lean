# SCRIPT: R3_MOMENTS
# The window-moment ledger, orders 2-4, on every data set with every null.
# Interior windows of length u (fully inside [0, N-1]); a_t = count. Per-window factorial moments m_r = mean C(a_t, r).
# Theorem D: sum_t C(a_t, r) = sum over pairs with lag d < u of (u-d) C(rank gap - 1, r-2)  (exact, all windows).
# Order 2 (m2, the Fano factor F = var/mean) is a pair statistic (blind).  Orders 3 and 4 are read CONDITIONALLY on the
# lower orders through closure ratios that equal 1 for a Poisson count:
#   K3 = (3/2) m3 m1 / m2^2,   K4 = (4/3) m4 m2 / m3^2.
# K3, K4 differ from the null only if the triples / quadruples differ beyond what the pair statistics already set.
# Nulls per set: 20 matched random sets (k, N, both end marks kept; not Sidon), 20 gap-shuffles (the ruler's own consecutive
# gaps in random order: same k, N and gap multiset; Sidon not kept), the mirror (identity, checked), homometric pair.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import exact_optima, load_records, singer, bose, best_cut, dilate, HOMO_R, HOMO_S
from math import comb

def interior_counts(A, u):
    A = np.asarray(A); N = int(A[-1]) + 1
    ind = np.zeros(N, np.int64); ind[A] = 1; cs = np.concatenate([[0], np.cumsum(ind)])
    return cs[u:N + 1] - cs[:N - u + 1]

def readings(A, u):
    a = interior_counts(A, u).astype(float)
    m1 = a.mean(); m2 = (a * (a - 1) / 2).mean(); m3 = (a * (a - 1) * (a - 2) / 6).mean(); m4 = (a * (a - 1) * (a - 2) * (a - 3) / 24).mean()
    F = a.var() / m1 if m1 > 0 else np.nan
    K3 = 1.5 * m3 * m1 / m2 ** 2 if m2 > 0 else np.nan
    K4 = (4 / 3) * m4 * m2 / m3 ** 2 if m3 > 0 else np.nan
    return dict(m1=m1, m2=m2, m3=m3, m4=m4, F=F, K3=K3, K4=K4)

def matched(A, rng):
    k = len(A); N = A[-1] + 1
    return sorted([0, N - 1] + rng.choice(np.arange(1, N - 1), k - 2, replace=False).tolist())

def gshuffle(A, rng):
    g = np.diff(A); g = rng.permutation(g)
    return np.concatenate([[0], np.cumsum(g)]).tolist()

def thmD_check(A, u, r):
    a = np.array([sum(1 for x in A if t <= x <= t + u - 1) for t in range(-(u - 1), A[-1] + 1)])
    lhs = sum(comb(int(x), r) for x in a)
    k = len(A)
    rhs = sum((u - (A[j] - A[i])) * comb(j - i - 1, r - 2) for i in range(k) for j in range(i + 1, k) if A[j] - A[i] < u)
    return lhs == rhs

def sets():
    D = [("optimal", k, A) for k, A in exact_optima().items() if k >= 10]
    D += [("record", k, A) for k, L, A in load_records() if k >= 29 and (k <= 400 or k in (538, 606, 833, 1312, 1601, 2046))]
    rng = np.random.default_rng(4)
    for q in (31, 61, 101, 151):
        S, v = singer(q)
        for lam in [1] + rng.choice([l for l in range(2, v) if math.gcd(l, v) == 1], 3, replace=False).tolist():
            D.append(("singer", q + 1, best_cut(dilate(S, v, int(lam)), v)))
    for q in (31, 61, 101):
        B, m = bose(q); D.append(("bose", q, best_cut(B, m)))
    return D

if __name__ == "__main__":
    rng = np.random.default_rng(2027)
    # identities first
    okD = all(thmD_check(A, u, r) for A in (HOMO_R, HOMO_S, exact_optima()[12]) for u in (5, 9, 14) for r in (2, 3, 4))
    mir = all(abs(readings(A, u)[key] - readings(sorted(A[-1] - x for x in A), u)[key]) < 1e-12
              for A in (exact_optima()[20], HOMO_R) for u in (6, 11) for key in ("m2", "m3", "m4"))
    print("Theorem D (r=2,3,4) exact on checks:", okD, "| mirror leaves every interior moment unchanged:", mir)
    sep = {key: 0 for key in ("m2", "m3", "m4", "F", "K3", "K4")}
    for u in range(2, 32):
        r1, r2 = readings(HOMO_R, u), readings(HOMO_S, u)
        for key in sep:
            if not (np.isnan(r1[key]) and np.isnan(r2[key])) and abs(r1[key] - r2[key]) > 1e-12:
                sep[key] += 1
    print("homometric pair, interior windows, u=2..31, separations:", sep)
    out = []
    for fam, k, A in sets():
        N = A[-1] + 1
        nulls = {"random": [matched(A, rng) for _ in range(20)], "gapshuffle": [gshuffle(A, rng) for _ in range(20)]}
        for ul, u in (("sqrtN", int(round(N ** .5))), ("N34", int(round(N ** .75))), ("sqrtkN", int(round(math.sqrt(k * N))))):
            if u >= N - 2:
                continue
            r = readings(A, u); row = dict(fam=fam, k=k, N=N, ulab=ul, u=u, **r)
            for nn, L in nulls.items():
                vals = {key: np.array([readings(B, u)[key] for B in L]) for key in ("F", "K3", "K4")}
                for key, v in vals.items():
                    v = v[~np.isnan(v)]
                    if len(v) > 2 and v.std() > 0 and not np.isnan(r[key]):
                        row["z_%s_%s" % (key, nn)] = float((r[key] - v.mean()) / v.std())
                        row["null_%s_%s" % (key, nn)] = float(v.mean())
            out.append(row)
    json.dump(out, open("/home/claude/bb/true_r3/r3_moments_out.json", "w"), indent=0)
    print("\nmedian z-score of the set against its 20 nulls (and share of sets with z < -2 / z > +2)")
    for fam in ("optimal", "record", "singer", "bose"):
        for ul in ("sqrtN", "N34", "sqrtkN"):
            rr = [r for r in out if r["fam"] == fam and r["ulab"] == ul]
            line = "%-8s %-7s n=%3d" % (fam, ul, len(rr))
            for key in ("F", "K3", "K4"):
                for nn in ("random", "gapshuffle"):
                    z = np.array([r.get("z_%s_%s" % (key, nn), np.nan) for r in rr]); z = z[~np.isnan(z)]
                    if len(z):
                        line += " | %s/%s %+.1f (%.0f%%/%.0f%%)" % (key, nn[:4], np.median(z), 100 * np.mean(z < -2), 100 * np.mean(z > 2))
            print(line)
        vals = [r for r in out if r["fam"] == fam and r["ulab"] == "N34"]
        print("          at N^(3/4): median value F %.3f K3 %.3f K4 %.3f ; random-null means F %.3f K3 %.3f K4 %.3f" % (
            np.median([r["F"] for r in vals]), np.nanmedian([r["K3"] for r in vals]), np.nanmedian([r["K4"] for r in vals]),
            np.nanmedian([r.get("null_F_random", np.nan) for r in vals]), np.nanmedian([r.get("null_K3_random", np.nan) for r in vals]),
            np.nanmedian([r.get("null_K4_random", np.nan) for r in vals])))
