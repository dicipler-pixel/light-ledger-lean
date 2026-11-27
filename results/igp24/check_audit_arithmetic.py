#!/usr/bin/env python3
"""Check, in exact arithmetic, every arithmetic claim in the IGP24 audit text that needs no
Galois-group package.  Nothing here decides a Galois-group label -- that is done, without Magma,
by check_24T713_label.py; this file separates arithmetic that holds from arithmetic that does not.

Claims checked (numbered as they are reported):
  A1  a^4 - 8a^2 + 3 is irreducible over Q, disc = 129792 (non-square), 4 real roots,
      Galois group D4 (order 8).
  A2  c^3 + c^2 - 2c - 1 is irreducible, disc = 49 = 7^2, cyclic (order 3).
  A3  a^4 + 5 = 2(a^2 - 2)^2 in Q(a).
  A4  norms N(a+4), N(a-4), N(2a-3), N(2a+1), N(2a+3).
  A5  the signature rule r1 = 2 * #{sigma : sigma(t) > 0} over the 12 embeddings of Q(a,c),
      applied to t = a+4, a-4, 2a-3, 2a+1, 2a+3.
  A6  beta^2 = a + 4 gives a degree-8 polynomial P8; Res(P8, c^3+c^2-2c-1) has degree 24,
      is irreducible over Q and has 24 real roots.
  A7  |S4 x S6| = 17280 = 2^7*3^3*5 has no subgroup of order 768 = 2^8*3 (Lagrange).
"""
import sympy as sp

x, y = sp.symbols('x y')
f = x**4 - 8*x**2 + 3
g = x**3 + x**2 - 2*x - 1
out = []

def say(tag, text):
    out.append(f"{tag}: {text}")
    print(f"{tag}: {text}")

# A1 ---------------------------------------------------------------- quartic
disc_f = sp.discriminant(f, x)
roots_f = sp.Polys(f, x).all_roots() if False else sp.real_roots(f)
say("A1", f"disc = {sp.factorint(disc_f)} = {disc_f}; square? {sp.sqrt(disc_f).is_rational}")
say("A1", f"irreducible over Q: {sp.Poly(f, x).is_irreducible};  real roots: {len(roots_f)}")
rts = sorted([sp.nsimplify(r) for r in sp.Poly(f, x).all_roots()], key=lambda z: sp.N(z))
say("A1", "roots numerically: " + ", ".join(f"{sp.N(r, 12)}" for r in rts))
try:
    Gf = sp.polys.numberfields.galoisgroups.galois_group(sp.Poly(f, x))
    say("A1", f"Galois group by sympy: {Gf}")
except Exception as e:                                        # pragma: no cover
    say("A1", f"Galois group not computed by sympy: {e}")

# A2 ---------------------------------------------------------------- cubic
disc_g = sp.discriminant(g, x)
say("A2", f"disc = {disc_g} = {sp.factorint(disc_g)} (square: {sp.sqrt(disc_g).is_rational}); "
          f"irreducible: {sp.Poly(g, x).is_irreducible}; real roots: {len(sp.real_roots(g))}")
try:
    Gg = sp.polys.numberfields.galoisgroups.galois_group(sp.Poly(g, x))
    say("A2", f"Galois group by sympy: {Gg}")
except Exception as e:                                        # pragma: no cover
    say("A2", f"Galois group not computed by sympy: {e}")

# A3 ---------------------------------------------------------------- identity in Q(a)
ident = (f.subs(x, sp.Symbol('xi')) )
say("A3", f"a^4 + 5 - 2(a^2-2)^2 reduces mod f to "
          f"{sp.rem(x**4 + 5 - 2*(x**2 - 2)**2, f, x)}  (0 means the identity holds in Q(a))")

# A4 ---------------------------------------------------------------- norms, N(a - r) = f(r)
for name, expr in (("N(a+4)", x + 4), ("N(a-4)", x - 4),
                   ("N(2a-3)", 2*x - 3), ("N(2a+1)", 2*x + 1), ("N(2a+3)", 2*x + 3)):
    val = sp.resultant(f, expr, x)     # = prod over roots a_i of expr(a_i)
    say("A4", f"{name} = {val}")

# A5 ------------------------------------------------- signature rule over Q(a,c), [Q(a,c):Q] = 12
# the cubic's three embeddings fix every element of Q(a); so for t in Q(a),
#   #{sigma : sigma(t) > 0} = 3 * #{tau in Emb(Q(a)) : tau(t) > 0}
prec = 60
numer = [sp.N(r, prec) for r in sp.Poly(f, x).all_roots() if sp.im(r) == 0]
say("A5", f"Q(a) is totally real: {len(numer)} real embeddings of the 4")
for name, tfun in (("a+4", lambda a: a + 4), ("a-4", lambda a: a - 4),
                   ("2a-3", lambda a: 2*a - 3), ("2a+1", lambda a: 2*a + 1),
                   ("2a+3", lambda a: 2*a + 3)):
    pos = sum(1 for a in numer if sp.N(tfun(a), prec) > 0)
    say("A5", f"t = {name}: #{'{'}tau : tau(t)>0{'}'} = {pos} of 4, so "
              f"#{'{'}sigma : sigma(t)>0{'}'} = {3*pos} of 12 and r1 = 2*{3*pos} = {6*pos}")

# A6 ------------------------------------------------------------- P8 and the degree-24 resultant
# beta^2 = a + 4 with a = beta^2 - 4, so P8(beta) = f(beta^2 - 4)
P8 = sp.expand(f.subs(x, y**2 - 4))
P8 = sp.Poly(P8, y)
say("A6", f"P8(y) = {P8.as_expr()}")
say("A6", f"P8 irreducible over Q: {P8.is_irreducible};  degree {P8.degree()};  "
          f"real roots {len(sp.real_roots(P8.as_expr()))}")
P24 = sp.Poly(sp.resultant(P8.as_expr(), g.subs(x, y), y), y)
# resultant in y of P8(y) and g(y) would be a constant; the compositum needs the sum:
P24s = sp.Poly(sp.resultant(P8.as_expr(), g.subs(x, y - x), y), x)
cands = {"Res_y(P8(y), g(x-y))  [beta + c]": P24s}
for name, Q in cands.items():
    deg = Q.degree()
    irr = Q.is_irreducible
    nreal = Q.count_roots()          # Sturm: exact number of distinct real roots
    say("A6", f"{name}: degree {deg}, irreducible {irr}, distinct real roots {nreal}, "
              f"disc sign {sp.sign(sp.discriminant(Q.as_expr(), x))}")

# A7 ---------------------------------------------------------------- Lagrange
say("A7", f"|S4 x S6| = {sp.factorial(4)*sp.factorial(6)} = {sp.factorint(sp.factorial(4)*sp.factorial(6))}; "
          f"768 = {sp.factorint(768)};  2^8 does not divide 2^7*3^3*5, so no subgroup of order 768")

open('results/igp24/check_audit_arithmetic.out', 'w').write("\n".join(out) + "\n")
