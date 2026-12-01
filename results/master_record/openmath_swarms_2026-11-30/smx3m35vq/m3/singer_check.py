"""Audit of the arithmetic the tree uses for Singer difference sets:
   v = q^2+q+1 = Phi_3(q), k = q+1, k(k-1) = v-1.
Claims (results/erdos30/L2_instrument/lambda/PROJECTION_TABLE.md:227, results/STATE_OF_WORK.md:71):
   (i) every prime p != 3 dividing v has ord_p(q) = 3, hence p = 1 mod 3;
   (ii) 3 || v exactly when q = 1 mod 3;  hence p_min = 3 iff q = 1 mod 3.
Also the five parameter sets named in the audit brief."""
from sympy import factorint

def is_prime_power(n):
    if n < 2: return None
    f = factorint(n)
    if len(f) == 1:
        p, e = next(iter(f.items()))
        return (p, e)
    return None

def ord_mod(a, p):
    if a % p == 0: return None
    x, o = a % p, 1
    while x != 1:
        x, o = x * a % p, o + 1
    return o

def check(q):
    v = q*q + q + 1
    k = q + 1
    f = factorint(v)
    out = {"q": q, "v": v, "k": k, "fac": f, "v3": f.get(3, 0),
           "orders": {p: ord_mod(q, p) for p in f},
           "bad_mod3": [p for p in f if p != 3 and p % 3 != 1],
           "bad_ord": [p for p in f if p != 3 and ord_mod(q, p) != 3],
           "diffset": k*(k-1) == v-1}
    return out

print("== the five parameter sets named in the brief ==")
print(" (21,5,1),(57,8,1),(91,10,1),(1057,33,1),(59293,244,1): q = k-1, v = q^2+q+1")
for q in [4, 7, 9, 32, 243]:
    r = check(q)
    print(f"  q={q:4d} v={r['v']:6d} k={r['k']:4d} k(k-1)=v-1:{r['diffset']}  v={r['fac']}"
          f"  ord_p(q):{r['orders']}  p!=3 with p!=1 mod 3:{r['bad_mod3'] or 'none'}"
          f"  p!=3 with ord!=3:{r['bad_ord'] or 'none'}")

print("\n== all prime powers q <= 500 (the range the tree claims: '114 cases') ==")
pp = [n for n in range(2, 501) if is_prime_power(n)]
print("number of prime powers q <= 500:", len(pp))
bad_mod, bad_ord, bad_v3, bad_diff = [], [], [], []
v3_iff = True
for q in pp:
    r = check(q)
    if r["bad_mod3"]: bad_mod.append((q, r["bad_mod3"]))
    if r["bad_ord"]: bad_ord.append((q, r["bad_ord"]))
    if not r["diffset"]: bad_diff.append(q)
    if (r["v3"] == 1) != (q % 3 == 1) or r["v3"] > 1: bad_v3.append((q, r["v3"]))
    if (min(r["fac"]) == 3) != (q % 3 == 1): v3_iff = False
print("violations of 'p != 3 => p = 1 mod 3':", bad_mod or "none")
print("violations of 'p != 3 => ord_p(q) = 3':", bad_ord or "none")
print("violations of '3 || v iff q = 1 mod 3':", bad_v3 or "none")
print("k(k-1) = v-1 for all:", not bad_diff)
print("p_min = 3  <=>  q = 1 mod 3 for all:", v3_iff)
print("count with 3 | v (= the tree's 56 p_min=3 cases up to 500):", sum(1 for q in pp if q % 3 == 1))
print("count with q != 1 mod 3 (p_min > 3):", sum(1 for q in pp if q % 3 != 1))

print("\n== the exceptional case worth naming: q = 4, v = 21 ==  3*7 (3 || v) ==")
print("  and q = 9, v = 91 = 7*13: both prime factors = 1 mod 3, ord_7(9)=%d ord_13(9)=%d"
      % (ord_mod(9, 7), ord_mod(9, 13)))
