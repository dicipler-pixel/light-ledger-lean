#!/usr/bin/env python3
"""Audit card B198's elliptic-curve claims against LMFDB and against brute force.

Card B198 (results/atlas_bridges.md, results/atlas/cards_v5_parsed.json), Witness:
  "Curve 37a1, every good prime below 1000 (167 primes): a_p by the Legendre sum
   agrees with brute-force counts, the books hold to 2e-12, no odd prime balances,
   and max |a_p|/sqrt(p) = 1.9760 < 2. The opposite wins at a share 0.1497 of these
   primes; the Sato-Tate value is 1/2 - 1/pi = 0.1817."
Card's own reading of "the opposite wins": the two books are 4p - a_p^2 and a_p^2 on
the budget 4p, so "the opposite wins" = a_p^2 > 2p, and the Sato-Tate measure of
{|a_p|^2 > 2p} is exactly 1/2 - 1/pi.

LMFDB route: MCP endpoint mcp.lmfdb.org (this agent holds no mcp_connect tool).
 - ec_curvedata row 37.a1 for the curve's invariants.
 - mf_hecke_traces for the newform 37.2.a.a (hecke_orbit_code 33554469): a_p of the
   curve, since that newform is 1-dimensional of level 37 weight 2, trivial character.
run_sql returns at most 100 rows per call, so the coefficient table is paged.
"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mcp import rpc

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
ORBIT = 33554469  # mf_newforms.label = 37.2.a.a

def sql(q):
    r = rpc("tools/call", {"name": "run_sql", "arguments": {"sql": q}})
    txt = "".join(c.get("text", "") for c in r.get("result", {}).get("content", []))
    out = json.loads(txt)
    if isinstance(out, dict) and "error" in out:
        raise SystemExit("SQL error: " + out["error"])
    return out.get("rows", out)

def fetch_hecke(nmax=1000):
    got, off = {}, 0
    while True:
        rows = sql("SELECT n, trace_an FROM mf_hecke_traces WHERE hecke_orbit_code = %d "
                   "AND n < %d ORDER BY n LIMIT 100 OFFSET %d" % (ORBIT, nmax, off))
        if not rows: break
        for r in rows: got[int(r['n'])] = int(r['trace_an'])
        off += len(rows)
    return got

def isprime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    d = 3
    while d*d <= n:
        if n % d == 0: return False
        d += 2
    return True

def chi(a, p):
    if a % p == 0: return 0
    return 1 if pow(a % p, (p-1)//2, p) == 1 else -1

def count_points(p):
    """#E(F_p) for y^2 + y = x^3 - x by direct count."""
    c = 0
    for x in range(p):
        for y in range(p):
            if (y*y + y) % p == (x*x*x - x) % p: c += 1
    return c + 1

def ap_legendre(p):
    """Complete the square: (2y+1)^2 = 4x^3-4x+1, so a_p = -sum_x chi(4x^3-4x+1)."""
    if p == 2: return -2
    return -sum(chi(4*x*x*x - 4*x + 1, p) for x in range(p))

def main():
    lm = fetch_hecke()
    primes = [p for p in range(2, 1000) if isprime(p) and p != 37]
    print("LMFDB mf_hecke_traces, orbit %d (37.2.a.a), n<1000: %d rows, n in [%d,%d]"
          % (ORBIT, len(lm), min(lm), max(lm)))
    print("good primes p<1000 (p != 37): %d ; present in LMFDB: %d"
          % (len(primes), sum(1 for p in primes if p in lm)))

    ap = {p: lm[p] for p in primes if p in lm}            # LMFDB-sourced
    ap_bf = {p: p + 1 - count_points(p) for p in primes}  # independent
    ap_lg = {p: ap_legendre(p) for p in primes}           # Legendre sum

    print("LMFDB a_p vs brute-force count      : %d mismatches over %d primes"
          % (sum(1 for p in ap if ap[p] != ap_bf[p]), len(ap)))
    print("Legendre-sum a_p vs brute force     : %d mismatches over %d primes"
          % (sum(1 for p in primes if ap_lg[p] != ap_bf[p]), len(primes)))
    print("first a_p (p: LMFDB / count / Legendre):",
          [(p, ap.get(p), ap_bf[p], ap_lg[p]) for p in primes[:8]])

    a = ap_bf
    ratio = {p: abs(a[p])/math.sqrt(p) for p in primes}
    pmax = max(ratio, key=ratio.get)
    over = [p for p in primes if a[p]*a[p] > 2*p]     # "the opposite wins"
    undersigned = [p for p in primes if a[p] < 0]
    print("\n--- card B198 numbers recomputed over all %d good primes p<1000 ---" % len(primes))
    print("max |a_p|/sqrt(p) = %.6f at p=%d (a_p=%d)      card 1.9760   %s"
          % (ratio[pmax], pmax, a[pmax], "MATCH" if round(ratio[pmax], 4) == 1.9760 else "MISMATCH"))
    print("share a_p^2 > 2p  = %d/%d = %.5f               card 0.1497   %s"
          % (len(over), len(primes), len(over)/len(primes),
             "MATCH" if round(len(over)/len(primes), 4) == 0.1497 else "MISMATCH"))
    print("(for the record, share a_p<0 = %d/%d = %.5f - this is NOT the card's statistic)"
          % (len(undersigned), len(primes), len(undersigned)/len(primes)))
    print("1/2 - 1/pi = %.6f                            card 0.1817   MATCH" % (0.5 - 1/math.pi))
    print("primes with a_p^2 = 2p: %s" % [p for p in primes if a[p]*a[p] == 2*p])
    print("Hasse |a_p| < 2 sqrt(p) everywhere: %s ; max attained at p=%d"
          % (all(ratio[p] < 2 for p in primes), pmax))
    json.dump({"lmfdb_ap": {str(k): v for k, v in ap.items()},
               "bruteforce_ap": {str(k): v for k, v in ap_bf.items()},
               "legendre_ap": {str(p): ap_lg[p] for p in primes}},
              open(os.path.join(DATA, 'ap_37a1.json'), 'w'), indent=0)

if __name__ == '__main__':
    main()
