"""The ladder in the critical-atom variable (see crit.py / windowlaw.py).

Per (q, r = t q): exact law of N, then exact M_m for m = 1,2,..., giving
    p0 = Pr(N=0), value_m = 1 - M_m = p0 - slack_m,
    slack_m = M_m - (1-p0),  p0crit(m) = 1 - (1-p0)/M_m,
    m* = min{m : value_m > 0},   m_c = min{m : M_m = 1-p0}.
"""
import json, sys
from fractions import Fraction
import windowlaw as W
import crit

def run(q, tlist=tuple(range(1, 11)), cap=26):
    rows = []
    for t in tlist:
        r = t * q
        out = W.law(q, r)
        k, p0, H, tot = out["k"], out["p0"], out["H"], out["samples"]
        prob = [Fraction(H[n], tot) for n in range(1, k + 1)]
        maxN = max(n for n in range(k + 1) if H[n])
        ladder = []
        mstar = mc = None
        if p0 == 0:      # value_m <= p0 = 0 for every m: no certificate can exist
            rows.append({"q": q, "t": t, "r": r, "k": k, "v": out["v"], "p0": str(p0),
                         "lambda": str(Fraction(k * r, out["v"])), "mstar": None, "mc": None,
                         "maxN": maxN, "ladder": [], "dead": "p0=0"})
            print("q=%2d t=%2d r=%3d p0=0 (dead: no empty window at all)" % (q, t, r), flush=True)
            continue
        for m in range(1, min(cap, k, maxN + 1) + 1):
            res = crit.mass_lp(prob, k, m)
            if res["value"] is None:
                ladder.append({"m": m, "exact": False, "why": res.get("why")})
                break
            M = res["value"]
            val = 1 - M
            slack = M - (1 - p0)
            ladder.append({"m": m, "M": str(M), "value": str(val), "slack": str(slack),
                           "p0crit": str(1 - (1 - p0) / M),
                           "support": [int(s) + 1 for s in res["support"]],
                           "beta": [str(x) for x in res["beta"]],
                           "y": [str(x) for x in res["y"]],
                           "exact": True})
            if mstar is None and val > 0:
                mstar = m
            if mc is None and M == 1 - p0:
                mc = m
                break
        rows.append({"q": q, "t": t, "r": r, "k": k, "v": out["v"], "p0": str(p0),
                     "lambda": str(Fraction(k * r, out["v"])), "mstar": mstar, "mc": mc,
                     "maxN": max(n for n in range(k + 1) if H[n]), "ladder": ladder})
        print("q=%2d t=%2d r=%3d p0=%.6f m*=%s mc=%s maxN=%d"
              % (q, t, r, float(p0), mstar, mc, rows[-1]["maxN"]), flush=True)
    return rows

if __name__ == "__main__":
    qs = [int(x) for x in sys.argv[1].split(",")]
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else 26
    out = []
    for q in qs:
        out += run(q, cap=cap)
    fn = "ladder_atom_%s.json" % sys.argv[1].replace(",", "_")
    with open(fn, "w") as f:
        json.dump(out, f)
    print("wrote", fn)
