# SCRIPT: EYE_DILATES_PIGEONHOLE
# (a) Phase-turned dilates: every multiplier orbit representative of the Singer set at q=31 and q=61, cut at its largest gap.
#     Read E=k^2-N and the ledger split at u*=sqrt(kN): does any wall piece predict which dilate makes the better ruler?
# (b) Offset pigeonhole (label-space bubble with a max wall): for every set, k <= g + (m+1)/2 + w_m/m,
#     g=(N-1)/(k-1), w_m = max_i (a_{i+m}-a_i) - m g. Report the best m, the bound, and beta = w/g at that m.
# (c) Before/after record events: ledger readings for the record rulers and their neighbours in the witness file.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import *
from eye_ledger import ledger, lag_usage
from eye_rank_ledger import rank_ledger


def pigeonhole(A, mmax=None):
    A = np.asarray(sorted(A), dtype=np.int64)
    k = len(A); L = int(A[-1]); g = L / (k - 1)
    best = None
    for m in range(1, (mmax or k - 1) + 1):
        X = int((A[m:] - A[:-m]).max())
        M = m * k - m * (m + 1) // 2
        assert M <= X  # all spans of rank <= m are distinct and at most X_m
        w = X - m * g
        b = g + (m + 1) / 2 + w / m
        if best is None or b < best[0]:
            best = (b, m, w / g)
    return dict(k=k, N=L + 1, kPH=best[0], m=best[1], beta=best[2], ET=math.sqrt(L + 1) + (L + 1) ** 0.25 + 1)


def orbit_reps(v, q):
    seen = set(); reps = []
    for lam in range(1, v):
        if math.gcd(lam, v) != 1 or lam in seen:
            continue
        reps.append(lam)
        x = lam
        for _ in range(3):  # multiplier group of a Singer set contains q (and its powers), order 3
            seen.add(x); x = (x * q) % v
    return reps


if __name__ == "__main__":
    res = {"dilates": {}, "pigeonhole": [], "events": []}
    for q in (31, 61):
        S, v = singer(q)
        rows = []
        for lam in orbit_reps(v, q):
            A = best_cut(dilate(S, v, lam), v)
            k = len(A); N = A[-1] + 1
            u = int(round(math.sqrt(k * N)))
            r = ledger(A, u)
            rr = rank_ledger(A, max(1, int(round(N ** 0.25))))
            sl = r["ET"] - r["E"]
            rows.append(dict(lam=lam, E=r["E"], edge=r["EDGE"] / sl, lag=r["LAG"] / sl, int=r["INT"] / sl,
                             Fint=r["F_int"], Bunif=rr["B_over_unif"], Hshare=rr["H"] / (rr["H"] + rr["B"])))
        E = np.array([x["E"] for x in rows], float)
        summ = {}
        for key in ("edge", "lag", "int", "Fint", "Bunif", "Hshare"):
            vals = np.array([x[key] for x in rows], float)
            summ[key] = dict(mean=float(vals.mean()), sd=float(vals.std()), corr_with_E=float(np.corrcoef(vals, E)[0, 1]))
        res["dilates"][q] = dict(n=len(rows), E_min=float(E.min()), E_max=float(E.max()), E_mean=float(E.mean()), summary=summ)
        print("q=%d  %d dilate classes  E in [%d, %d]" % (q, len(rows), E.min(), E.max()))
        for key, s in summ.items():
            print("   %-7s mean %.3f sd %.3f corr(E) %+.3f" % (key, s["mean"], s["sd"], s["corr_with_E"]))
    # pigeonhole on everything
    sets = [("optimal", k, A) for k, A in exact_optima().items()]
    sets += [("record", k, A) for k, L, A in load_records() if 29 <= k <= 1601]
    for q in (31, 61, 101, 151):
        S, v = singer(q); sets.append(("singer_cut", q + 1, best_cut(S, v)))
    for p in (31, 61, 101):
        sets.append(("welch_costas", p - 1, welch_costas_sidon(p)))
    sets += [("homometric_R", 6, HOMO_R), ("homometric_S", 6, HOMO_S)]
    print("\npigeonhole bound k <= g + (m+1)/2 + w_m/m")
    for name, k, A in sets:
        r = pigeonhole(A, mmax=min(len(A) - 1, 400)); r["set"] = name
        res["pigeonhole"].append(r)
        if name != "record" or k in (29, 54, 89, 138, 179, 293, 361, 538, 606, 833, 1312, 1601):
            print("  %-13s k=%5d N=%8d  kPH=%9.1f (best m=%3d, beta=w/g=%.2f)   ET k-bound=%9.1f" % (name, k, r["N"], r["kPH"], r["m"], r["beta"], r["ET"]))
    # before/after record events: neighbours in the witness file
    R = json.load(open("/home/claude/bb/true_r1/eye_ledger_out.json"))
    rec = {(r["k"]): r for r in R if r["set"] == "record" and r["ulab"] == "u*=sqrt(kN)"}
    events = [(2043, 2044, 2045, 2046), (1311, 1312, 1313, 1314), (1598, 1599, 1600, 1601, 1603), (832, 833, 834), (605, 606, 607, 608), (536, 537, 538)]
    recs = {1312, 1601, 2046, 833, 606, 538}
    print("\nbefore/after record events (u*): k, excess-record?, c, EDGE%, LAG%, INT%, F_int")
    for grp in events:
        for k in grp:
            if k in rec:
                r = rec[k]; sl = r["ET"] - r["E"]
                line = dict(k=k, record=k in recs, c=r["c"], edge=r["EDGE"] / sl, lag=r["LAG"] / sl, int=r["INT"] / sl, Fint=r["F_int"])
                res["events"].append(line)
                print("  k=%5d %-6s c=%.3f  %5.1f %5.1f %5.1f  F_int=%.3f" % (k, "RECORD" if k in recs else "", r["c"], 100 * line["edge"], 100 * line["lag"], 100 * line["int"], r["F_int"]))
        print()
    json.dump(res, open("/home/claude/bb/true_r1/eye_dilates_pigeonhole_out.json", "w"), indent=1)
