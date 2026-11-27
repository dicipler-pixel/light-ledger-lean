"""Settle the label 24T713 for the audit's degree-24 field, without Magma.

The skeleton was settled in note_24T7418.md §7: the field is K24 = Q(beta, c) with
beta^2 = a+4 (a a root of a^4-8a^2+3, D4 quartic), c a root of the cyclic cubic
x^3+x^2-2x-1.  What was left open there was the *label* of the Galois group of the
degree-24 polynomial and hence its exact order.

Three steps do it, with two external tools (PARI/GP for a degree-8 Galois group, GAP for
the transitive-group label), and no degree-24 Galois computation anywhere:

 1. P24 = Res_y(P8(y), g(x-y)) is irreducible of degree 24 with 24 real roots   [sympy]
 2. Gal(P8) = 8T35 of order 128                                                  [PARI]
 3. L8 has degree a power of 2 and Q(c)/Q is Galois of degree 3, so L8 cap Q(c) = Q and
    Gal(L24) = Gal(L8) x C3, acting on the 24 embeddings as pairs (root of P8, root of g).
    GAP builds that product action: it is TransitiveGroup(24,713), order 384.        [GAP]

So |Gal(K24)| = 3*128 = 384 exactly -- §7's inequality "<= 384" is attained -- and the
label is 24T713, not 24T7418 (order 4608).  As a consistency check, every Frobenius cycle
type of P24 modulo the 500+ unramified primes below 4000 must occur in that group.

Run from this directory: python3 check_24T713_label.py
"""
import json, re, shutil, subprocess, sys
from pathlib import Path
from sympy import Poly, GF, Symbol, discriminant, resultant, factor_list
from sympy.ntheory import primerange

X, Y = Symbol('x'), Symbol('y')
P8 = Y**8 - 16*Y**6 + 88*Y**4 - 192*Y**2 + 131
G3 = X**3 + X**2 - 2*X - 1
P24 = Poly(resultant(P8, G3.subs(X, X - Y), Y), X)
FAIL = 0
def check(ok, msg):
    global FAIL
    print(("PASS  " if ok else "FAIL  ") + msg)
    if not ok:
        FAIL += 1

def tool(name):
    p = shutil.which(name) or f"/opt/math/bin/{name}"
    if not shutil.which(name) and not shutil.os.path.exists(p):
        sys.exit(f"{name} not found; this check needs PARI/GP and GAP")
    return p

# ---------------------------------------------------------------- 1. the polynomial
check(P24.degree() == 24, f"deg P24 = {P24.degree()}")
check(P24.all_coeffs()[0] == 1, "P24 is monic with integer coefficients")
facs = factor_list(P24, X)[1]
check(len(facs) == 1 and facs[0][1] == 1 and Poly(facs[0][0], X).degree() == 24,
      "P24 is irreducible over Q")
roots = P24.count_roots()
check(roots == 24, f"P24 has {roots} real roots, so K24 is totally real")
disc = int(discriminant(P24.as_expr(), X))

# --------------------------------------------- 2. Frobenius cycle types mod p
types, seen, nprime = [], set(), 0
for p in primerange(3, 4000):
    if disc % p == 0:
        continue
    _, fs = Poly(P24.as_expr(), X, domain=GF(p)).factor_list()
    if any(e != 1 for _, e in fs):
        continue
    degs = sorted(int(g.degree()) for g, _ in fs)
    if sum(degs) != 24:          # sum, not len: len counts distinct factors
        continue
    nprime += 1
    t = tuple(degs)
    if t not in seen:
        seen.add(t); types.append(list(t))
check(nprime > 400, f"{nprime} unramified primes below 4000 used")
check(len(types) >= 15, f"{len(types)} distinct Frobenius cycle types found")

# ------------------------------------------------------- 3. PARI: Gal(P8) = 8T35
gp_script = f"""
P8 = {str(P8).replace("**", "^")};
G = polgalois(P8);
print("POLGALOIS ", G[1], " ", G[2], " ", G[3], " ", G[4]);
quit;
"""
out = subprocess.run([tool("gp"), "-q"], input=gp_script, capture_output=True, text=True).stdout
m = re.search(r"POLGALOIS\s+(\d+)\s+(-?\d+)\s+(\d+)\s+(.*)", out)
check(m is not None, f"PARI polgalois ran: {out.strip()[:80]}")
order8, sign8, k8, name8 = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4).strip()
check(order8 == 128, f"Gal(P8) has order {order8} (PARI label 8T{k8}, {name8})")
check(k8 == 35, f"Gal(P8) is 8T{k8} = {name8}")

# ---------------------------------- 4. GAP: the product action is 24T713, order 384
GAP = f"""
LoadPackage("transgrp");;
Print("GAPVER ", GAPInfo.Version, " transgrp ", PackageInfo("transgrp")[1].Version, "\\n");
A := TransitiveGroup(8, {k8});
Print("AORDER ", Size(A), "\\n");
pt := function(i, j) return i + 8*(j-1); end;
liftA := function(a)
  local p, i, j; p := [];
  for i in [1..8] do for j in [1..3] do p[pt(i,j)] := pt(i^a, j); od; od;
  return PermList(p); end;
liftC := function(b)
  local p, i, j; p := [];
  for i in [1..8] do for j in [1..3] do p[pt(i,j)] := pt(i, j^b); od; od;
  return PermList(p); end;
gens := List(GeneratorsOfGroup(A), liftA);
Add(gens, liftC((1,2,3)));
G := Group(gens);
Print("GORDER ", Size(G), "\\n");
Print("GTRANS ", IsTransitive(G, [1..24]), "\\n");
Print("TID ", TransitiveIdentification(G), "\\n");
Print("TORDER ", Size(TransitiveGroup(24, TransitiveIdentification(G))), "\\n");
Print("EQ713 ", TransitiveGroup(24, TransitiveIdentification(G)) = TransitiveGroup(24,713), "\\n");
Print("ORD713 ", Size(TransitiveGroup(24,713)), "\\n");
Gtypes := Set(List(Elements(G), e -> SortedList(CycleLengths(e, [1..24]))));
obs := {json.dumps([list(t) for t in types])};
missing := Filtered(obs, t -> not t in Gtypes);
Print("NGTYPES ", Length(Gtypes), "\\n");
Print("MISSING ", Length(missing), " ", missing, "\\n");
QUIT;
"""
out = subprocess.run([tool("gap"), "-q"], input=GAP, capture_output=True, text=True).stdout
def grab(key):
    m = re.search(rf"^{key}\s+(.*)$", out, re.M)
    return m.group(1).strip() if m else None
check(grab("GORDER") == "384", f"product action has order {grab('GORDER')} = 3*{order8}")
check(grab("GTRANS") == "true", "the product action is transitive of degree 24")
check(grab("TID") == "713", f"TransitiveIdentification gives 24T{grab('TID')}")
check(grab("TORDER") == "384" and grab("ORD713") == "384", "24T713 has order 384")
check(grab("EQ713") == "true", "the product action IS TransitiveGroup(24,713)")
check(grab("MISSING") is not None and grab("MISSING").split()[0] == "0",
      f"every observed Frobenius type occurs in 24T713 (missing: {grab('MISSING')})")
check(grab("ORD713") != "4608", "in particular the group is not 24T7418, order 4608")
raw = (subprocess.run([tool("gp"), "--version"], capture_output=True, text=True)
       .stdout + subprocess.run([tool("gp"), "--version"], capture_output=True, text=True).stderr)
mv = re.search(r"Version\s+(\S+)", raw)
print(f"      tools: GAP {grab('GAPVER')}; PARI/GP {mv.group(1) if mv else '?'}")

json.dump({"P24": str(P24.as_expr()), "n_unramified_primes": nprime,
           "polgalois_P8": {"order": order8, "sign": sign8, "label": f"8T{k8}", "name": name8},
           "label_P24": f"24T{grab('TID')}", "order_P24": int(grab("GORDER") or 0),
           "gap": grab("GAPVER"),
           "frobenius_cycle_types": types},
          open(Path(__file__).resolve().parent / "check_24T713_label.json", "w"), indent=1)
print()
print("FAILURES:", FAIL)
sys.exit(1 if FAIL else 0)
