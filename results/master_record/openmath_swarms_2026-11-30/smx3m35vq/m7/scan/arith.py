#!/usr/bin/env python3
"""Arithmetic the tree asserts, checked exactly or to 1e-9 (fast: no sympy simplification in loops).

(1) Cyclotomic identity claimed by the tree's own audit (results/DB_AUDIT_2026-11-30.md sec.2):
    "x^2-x+1 is simultaneously Phi_3 (the cyclotomic polynomial defining v = Phi_3(q)), the
     defining polynomial of the discriminant -3 field, and the trefoil's Alexander polynomial".
    LMFDB's row for field 2.0.3.1 has coeffs [1,-1,1] = x^2-x+1. Check what that polynomial is.

(2) Singer parameters (v,k,lambda) = (q^2+q+1, q+1, 1) for the five sets the tree uses;
    every prime p | v with p != 3 has ord_p(q) = 3, hence p = 1 mod 3;
    3 || v exactly when q = 1 mod 3.

(3) Ramanujan sums c_d(n) = sum_{u in (Z/d)^*} e(nu/d):
    identity c_d(n) = mu(d/(d,n)) phi(d)/phi(d/(d,n)), bound |c_d(n)| <= (d,n),
    and the counterexample c_91(13) = -12 that refutes |c_d(n)| <= tau(d).
"""
import math, cmath
from sympy import totient, mobius, divisor_count, factorint, cyclotomic_poly, Poly, Symbol, expand, I, exp, pi, nsimplify, simplify

x = Symbol('x')

def sec(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)

sec("(1) What is x^2 - x + 1 ?")
p3, p6 = Poly(cyclotomic_poly(3, x), x), Poly(cyclotomic_poly(6, x), x)
claimed = Poly(x**2 - x + 1, x)
print("Phi_3(x) =", p3.as_expr(), "    Phi_6(x) =", p6.as_expr())
print("claimed  :", claimed.as_expr())
print("claimed == Phi_3 ?", claimed == p3, "    claimed == Phi_6 ?", claimed == p6)
print("Phi_3(-x) =", expand(p3.as_expr().subs(x, -x)))
print("disc(x^2+x+1) =", expand(1 - 4), " disc(x^2-x+1) =", expand(1 - 4),
      "  -> same quadratic field Q(sqrt(-3))")
print("trefoil Delta(t) = 1-t+t^2 = Phi_6(t); |Delta(-1)| =", abs(1 - (-1) + 1))
print("roots: x^2+x+1 -> exp(+-2 pi i/3) (primitive cube roots); x^2-x+1 -> exp(+-i pi/3) (primitive 6th)")

sec("(2) Singer parameters, v = q^2+q+1 = Phi_3(q)")
sets = [(21, 5, 1), (57, 8, 1), (91, 10, 1), (1057, 33, 1), (59293, 244, 1)]
def order(q, p):
    q %= p
    if q == 0: return None
    o, a = 1, q
    while a != 1:
        a = a * q % p; o += 1
        if o > p: return None
    return o
for (v, k, lam) in sets:
    q = int((-1 + math.isqrt(1 + 4*(v-1))) // 2)
    assert q*q + q + 1 == v and k == q + 1 and lam == 1
    f = factorint(v)
    facts = " * ".join("%d^%d" % (p, e) if e > 1 else "%d" % p for p, e in sorted(f.items()))
    res = [(p, order(q, p), p % 3) for p in sorted(f)]
    ok = all((o == 3 and r == 1) if p != 3 else True for p, o, r in res)
    print("(v,k,l)=(%d,%d,%d)  q=%d  v=%s  3|v: %s  prime-power exponents %s"
          % (v, k, lam, q, facts, v % 3 == 0, dict(f)))
    print("    (p, ord_p(q), p mod 3) =", res, " -> every p!=3 has ord 3 and p=1 mod 3:", ok)
print("\n3 || v exactly when q = 1 (mod 3):  q=1+3t -> v=3(1+3t+3t^2), and 1+3t+3t^2 = 1 mod 3")
for t in range(0, 10):
    q = 1 + 3*t; v = q*q + q + 1
    assert v == 3*(1 + 3*t + 3*t*t)
    print("   q=%3d v=%6d = 3*%4d, v mod 9 = %d" % (q, v, 1+3*t+3*t*t, v % 9))

sec("(3) Ramanujan sums")
def c_direct(d, n):
    """sum over units u mod d of exp(2 pi i u n / d), numeric."""
    s = 0j
    for u in range(1, d+1):
        if math.gcd(u, d) == 1:
            s += cmath.exp(2j * math.pi * u * n / d)
    return s
def c_formula(d, n):
    g = math.gcd(d, n); dd = d // g
    return mobius(dd) * totient(d) // totient(dd)

bad = [(d, n) for d in range(1, 60) for n in range(0, 3*d+2)
       if abs(c_direct(d, n) - c_formula(d, n)) > 1e-7]
print("identity c_d(n) = mu(d/(d,n)) phi(d)/phi(d/(d,n)) : %d failures, d<60, 0<=n<3d+2" % len(bad))
viol = [(d, n, c_formula(d, n), math.gcd(d, n)) for d in range(1, 200) for n in range(0, 4*d+7)
        if abs(c_formula(d, n)) > math.gcd(d, n)]
print("bound |c_d(n)| <= gcd(d,n) : %d violations, d<200, 0<=n<4d+7" % len(viol))
print("c_91(13) direct = %s ; formula = %d ; gcd(91,13) = %d ; tau(91) = %d"
      % (complex(round(c_direct(91, 13).real, 9), round(c_direct(91, 13).imag, 9)),
         c_formula(91, 13), math.gcd(91, 13), divisor_count(91)))
print("  |c_91(13)| = 12 > tau(91) = 4 : the struck-out bound |c_d| <= tau(d) is FALSE")
print("  12 <= gcd(91,13) = 13        : the corrected bound holds")
vt = [(d, n, c_formula(d, n), divisor_count(d)) for d in range(1, 100) for n in range(0, 4*d+7)
      if abs(c_formula(d, n)) > divisor_count(d)]
print("  |c_d(n)| > tau(d) at %d pairs with d<100; smallest d: %s"
      % (len(vt), sorted(vt, key=lambda t: t[0])[:5]))
eq = [(d, n, c_formula(d, n)) for d in range(1, 60) for n in range(1, 4*d+7)
      if abs(c_formula(d, n)) == math.gcd(d, n) and math.gcd(d, n) > 1]
print("  equality |c_d(n)| = gcd(d,n) > 1 at %d pairs, d<60, e.g. %s" % (len(eq), eq[:6]))
print("  c_d(0) = phi(d) exactly; so sup_n |c_d(n)| = max(phi(d), max over n>0) is attained")
print("  max_{n>=1, d<200} |c_d(n)|/gcd(d,n) = %.4f"
      % max(abs(c_formula(d, n))/math.gcd(d, n) for d in range(1, 200) for n in range(1, 4*d+7)))
