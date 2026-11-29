"""Exact U-average identity for the return counts, with the stabiliser correction.

Claim (proved in REPORT.md):
  sum_{rho in U} R(rho;r) = phi(v) + sum_{y in W_0, y != 0} |U_y| * |W_0 cap yU|
where U = (Z/v)^*, U_y = {rho in U : rho y = y} is the stabiliser of y and
yU = {rho y : rho in U} is the orbit (the set of residues with gcd = gcd(y,v)).
The naive form without |U_y| (asserting |W_0 cap yU| alone) is FALSE for composite v;
this script exposes that and verifies the corrected form.  All integers.
"""
import json, math, sys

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

def main(qmax=32):
    sets = singer_sets()
    ok = fail_naive = fail_fixed = 0
    report = []
    for q in [q for q in sorted(sets) if q <= qmax]:
        v, D = sets[q]
        us = [u for u in range(1, v) if math.gcd(u, v) == 1]
        phi = len(us)
        for r in sorted(set([q, 2*q, 4*q, max(1, int(round(q*math.log(q))))])):
            if r >= v: continue
            Rsum = sum(sum(1 for x in range(r) if (rho*x) % v < r) for rho in us)
            naive = phi + sum(1 for x in range(1, r) for y in range(r) if math.gcd(x, v) == math.gcd(y, v))
            fixed = phi
            for y in range(1, r):
                orb = set((rho*y) % v for rho in us)
                stab = phi // len(orb)
                fixed += stab * sum(1 for z in orb if z < r)
            if naive == Rsum: fail_naive += 0
            ok += (fixed == Rsum)
            fail_fixed += (fixed != Rsum)
            report.append(dict(q=q, v=v, r=r, Rsum=Rsum, naive_rhs=naive, fixed_rhs=fixed,
                               naive_ok=(naive == Rsum), fixed_ok=(fixed == Rsum),
                               mean_over_units=float(Rsum)/phi))
            print("q=%3d v=%5d r=%4d  Rsum=%6d  naive=%6d %s  fixed=%6d %s"
                  % (q, v, r, Rsum, naive, "ok " if naive == Rsum else "FAIL",
                     fixed, "ok" if fixed == Rsum else "FAIL"), flush=True)
    json.dump(report, open("identity_check.json", "w"), indent=1)
    print("fixed identity: %d ok, %d fail ; naive form fails on %d rows"
          % (ok, fail_fixed, sum(1 for e in report if not e["naive_ok"])))

if __name__ == "__main__":
    main()
