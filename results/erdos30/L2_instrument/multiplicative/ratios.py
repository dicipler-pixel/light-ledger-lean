"""Multiplicative-side quantities of the Singer family  (swarm smx1f7u04, m2, d9).

Setting: D a Singer difference set in Z_v, v = q^2+q+1, k = q+1, U = (Z/v)^*.
The max-gap statement is a COVERING statement for multiplicatively scaled intervals:
    Gamma(uD) >= r  <=>  exists a with  D cap (W_a / u) = empty,   W_a = {a,...,a+r-1}.
The local quantity of that family is the return count of a unit on an interval
    R(rho; r) = #{x in W_0 : rho*x mod v in W_0}      (rho in U),
and pair intersections of scaled intervals obey
    |(W_a/u) cap (W_b/u')| = #{y in W_a : rho*y in W_b},   rho = u'/u.
So everything second-order about the scaled-interval family is a function of the
R(rho; a,b).  This script computes those exactly (integers only), plus the exact
U-average identity
    sum_{rho in U} R(rho) = phi(v) + #{(x,y) in W_0^2 : x != 0, gcd(x,v)=gcd(y,v)}.
"""
import json, math
import numpy as np

PATH = "/workspace/nucleus/work/projects/p-53201fa78a4546d781a31ed3f7a486be/repo/results/erdos30/D_constructions/constructions256.json"

def singer_sets(path=PATH):
    out = {}
    for rec in json.load(open(path)):
        if rec.get("construction") != "Singer trace-zero hyperplane":
            continue
        q, v, D = rec["q"], rec["period"], sorted(rec["original_D"])
        if len(D) == q + 1 and v == q*q + q + 1:
            out[q] = (v, D)
    return out

def units(v):
    return [u for u in range(1, v) if math.gcd(u, v) == 1]

def return_counts(us, v, r):
    x = np.arange(r, dtype=np.int64)
    return np.array([int(np.count_nonzero((rho * x) % v < r)) for rho in us], dtype=np.int64)

def identity_rhs(v, r):
    """phi(v) + #{(x,y) in W_0^2 : x != 0, gcd(x,v) = gcd(y,v)}"""
    gx = [math.gcd(x, v) for x in range(r)]
    cnt = {}
    for g in gx:
        cnt[g] = cnt.get(g, 0) + 1
    tot = sum(1 for x in range(1, r) for y in range(r) if math.gcd(x, v) == math.gcd(y, v))
    return tot + sum(1 for u in range(1, v) if math.gcd(u, v) == 1), cnt

def main(qmax=128, ident_qmax=64):
    sets = singer_sets()
    qs = [q for q in sorted(sets) if 4 <= q <= qmax]
    rows = []
    for q in qs:
        v, D = sets[q]; k = q + 1
        us = units(v); phi = len(us)
        rs = sorted(set([q, 2*q, 4*q, 8*q,
                         max(1, int(round(1.0*q*math.log(q)))),
                         max(1, int(round(2.0*q*math.log(q))))]))
        rs = [r for r in rs if 1 <= r < v]
        rec = dict(q=q, v=v, k=k, phi=phi)
        per_r = []
        for r in rs:
            R = return_counts(us, v, r)
            entry = dict(r=r, Rmin=int(R.min()), Rmax=int(R.max()),
                         Rsum=int(R.sum()), n=int(R.size),
                         top=sorted((int(t) for t in R), reverse=True)[:5],
                         random_value=float(r*r)/v,
                         mean_over_units=float(R.sum())/R.size)
            if q <= ident_qmax:
                rhs, _ = identity_rhs(v, r)
                entry["identity_rhs"] = rhs
                entry["identity_ok"] = (rhs == int(R.sum()))
            per_r.append(entry)
        rec["r_rows"] = per_r
        rows.append(rec)
        print("q=%3d v=%6d phi=%6d" % (q, v, phi), flush=True)
        for e in per_r:
            print("   r=%5d  Rmin=%4d Rmax=%5d  mean=%8.3f  r^2/v=%8.3f  max/(r^2/v)=%6.2f  top=%s %s"
                  % (e["r"], e["Rmin"], e["Rmax"], e["mean_over_units"], e["random_value"],
                     e["Rmax"]/e["random_value"] if e["random_value"] else -1, e["top"],
                     "IDOK" if e.get("identity_ok") else ("IDFAIL" if "identity_ok" in e else "")), flush=True)
    json.dump(rows, open("ratios_rows.json", "w"), indent=1)
    print("rows:", len(rows))

if __name__ == "__main__":
    main()
