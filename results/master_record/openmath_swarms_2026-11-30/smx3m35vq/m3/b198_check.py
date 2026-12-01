"""Audit of Atlas card B198 (results/atlas_bridges.md ~1586): 'LMFDB 37a1'.
Point counts are done from the a-invariants LMFDB stores (ec_curvedata.ainvs);
the resulting a_p are compared with LMFDB's own rows (mf_hecke_traces 37.2.a.a,
ec_classdata.aplist 37.a)."""
import json, statistics

def kron(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p-1)//2, p) == 1 else -1

def count(ainvs, p):
    """#E(F_p), E: y^2 + a1xy + a3y = x^3 + a2x^2 + a4x + a6."""
    a1, a2, a3, a4, a6 = [int(v) for v in ainvs]
    n = 1
    for x in range(p):
        B = (a1*x + a3) % p                 # coefficient of y
        C = -(x*x*x + a2*x*x + a4*x + a6) % p   # constant term
        n += 1 + kron(B*B - 4*C, p)
    return n

def ap(ainvs, p): return p + 1 - count(ainvs, p)

def primes(n):
    s = [True]*n; s[0] = s[1] = False
    for i in range(2, int(n**.5)+1):
        if s[i]:
            for j in range(i*i, n, i): s[j] = False
    return [i for i in range(n) if s[i]]

def chi(d, p):
    d %= p
    if d == 0: return 0
    return 1 if pow(d, (p-1)//2, p) == 1 else -1

lmfdb_ap = {int(k): int(v) for k, v in json.load(open('q/ap37.json')).items()}  # mf_hecke_traces
aplist25  = [-2,-3,-2,-1,-5,-2,0,0,2,6,-4,-1]                                     # ec_classdata 37.a.plist[:12]
A37 = ["0", "0", "1", "-1", "0"]

# sanity: classical counts
print("sanity #E(F_5) =", count(A37, 5), "(expected 8, a_5 = -2),  #E(F_2) =", count(A37, 2), "(expected 5)")

ps = [p for p in primes(1000) if p != 37]
mine = {p: ap(A37, p) for p in ps}
print("\n== (1) point count on LMFDB's model of 37.a1 vs LMFDB's own a_p ==")
print("mf_hecke_traces (37.2.a.a), primes < 1000, p != 37:", len(ps),
      "| disagreements:", [(p, mine[p], lmfdb_ap[p]) for p in ps if mine[p] != lmfdb_ap[p]] or "none")
print("ec_classdata aplist first 12 (p=2..37):", aplist25)
print("my a_p for p=2..37               :", [ (p, ap(A37,p)) for p in primes(38)])

print("\n== (2) Hasse |a_p| <= 2 sqrt p ==")
print("violations:", [(p, mine[p]) for p in ps if mine[p]**2 > 4*p] or "none (168 primes)",
      "| equality |a_p| = 2 sqrt p at:", [p for p in ps if mine[p]**2 == 4*p] or "no prime")

print("\n== (3) card: 'at an odd prime they never balance, since a_p^2 = 2p has no integer solution' ==")
print("odd p < 1000 with a_p^2 = 2p:", [p for p in ps if p > 2 and mine[p]**2 == 2*p] or "none")
print("p = 2 does balance: a_2 =", mine[2], "-> a_2^2 =", mine[2]**2, "= 2p")

print("\n== (4) books E^- = 4p - a_p^2 and E^+ = a_p^2 ==")
print("E^- + E^+ = 4p for every prime:", all(4*p - mine[p]**2 + mine[p]**2 == 4*p for p in ps))
print("range of E^-/(4p):", round(min((4*p-mine[p]**2)/(4*p) for p in ps), 4), "to",
      round(max((4*p-mine[p]**2)/(4*p) for p in ps), 4))

print("\n== (5) Sato-Tate consistency, x_p = a_p/(2 sqrt p)  [SU(2): E x=0, E x^2=1/4, E x^4=1/8] ==")
xs = [mine[p]/(2*p**0.5) for p in ps]
print("mean x = %.4f  mean x^2 = %.4f  mean x^4 = %.4f  fraction |x|>1 = %d/%d"
      % (statistics.mean(xs), statistics.mean([x*x for x in xs]),
         statistics.mean([x**4 for x in xs]), sum(1 for x in xs if abs(x) > 1), len(xs)))

print("\n== (6) quadratic twists: ec_curvedata rows with j = 110592/37 ==")
tw = [("37.a1", A37, 37), ("333.d1", ["0","0","1","-9","-7"], 333), ("592.e1", ["0","0","0","-16","-16"], 592),
      ("925.e1", ["0","0","1","-25","31"], 925), ("1369.e1", ["0","0","1","-1369","12663"], 1369),
      ("1813.a1", ["0","0","1","-49","-86"], 1813), ("2368.b1", ["0","0","0","-4","-2"], 2368),
      ("2368.q1", ["0","0","0","-4","2"], 2368)]
small = [p for p in primes(400) if p != 37]
for label, ainvs, cond in tw[1:]:
    aps = {p: ap(ainvs, p) for p in small}
    good = [p for p in small if cond % p]          # good reduction for E^d too
    okabs = all(abs(aps[p]) == abs(mine[p]) for p in good)
    cand = [d for d in range(-40, 41) if d and all(chi(d, p)*mine[p] == aps[p] for p in good)]
    fails = [(p, mine[p], aps[p], chi(cand[0], p)) for p in good if chi(cand[0], p)*mine[p] != aps[p]] if cand else None
    badexc = [(p, mine[p], aps[p]) for p in small if cond % p == 0]
    print(f"  {label:8s} cond {cond:5d} |a_p| = |a_p(37.a1)| on the {len(good)} good primes: {okabs}; "
          f"a_p' = (d/p)a_p for d in {cand}; failures: {fails}; bad-prime positions: {badexc}")
