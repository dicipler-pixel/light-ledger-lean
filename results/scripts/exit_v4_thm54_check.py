"""Check the proof of Theorem 5.4(b) of "The Weight Between and the Exit Line" v4 exactly,
in the paper's own convention, and reproduce the reading that produced the withdrawn finding A9.

The paper (proof of Thm 5.4(b)) writes: "Put W = w' and r = sqrt(E0 E_pi), so that k' = r/W",
and then "Lemma 5.1 makes w^2 and v^2 the roots of x^2 - (2W^2 - r^2 + u^2) x + W^2 (W^2 - r^2) = 0".
So r is the SQUARE ROOT of E0*Epi, and the roots are w^2, v^2 (the opened hoppings).

Result: every step is an exact identity. The withdrawn finding A9 substituted r := E0*Epi and
evaluated the quadratic at w'^2, v'^2; both are misreadings, and its two numeric witnesses
(-0.031515 and -0.178485) are what the *wrong-roots* reading computes: the paper's own quadratic
evaluated at the hidden-band values w'^2, v'^2 instead of the opened w^2, v^2.  Note Q(w'^2) = -u^2 w'^2 is
independent of r, so that number cannot discriminate between the two readings of r at all -- only the v'^2
value can, and it is the one that changes sign (+0.110914) when r is read as E0*Epi as well.
"""
import sympy as sp

W, r, u, x = sp.symbols('W r u x', positive=True)
delta = u**2 - r**2
D = sp.sqrt(4*W**2*u**2 + delta**2)

# Lemma 5.1 (paper): v'^2 + w'^2 = v^2 + w^2 - u^2, v'w' = vw, w'^2 - v'^2 = E0 Epi = r^2
vp2 = W**2 - r**2
S = 2*W**2 - r**2 + u**2          # v^2 + w^2
P = W**2*(W**2 - r**2)            # v^2 w^2
Q = x**2 - S*x + P

# the larger root (w > v) and the paper's expression for w^2 - v'^2
w2 = W**2 + (delta + D)/2
print("(1) w^2 - v'^2 = (u^2 + r^2 + D)/2 :",
      sp.simplify(sp.expand(w2 - vp2 - (u**2 + r**2 + D)/2)) == 0)
print("(2) Q(w^2) = 0 (reducing D^2 = 4W^2u^2 + delta^2) :",
      sp.simplify(sp.expand(Q.subs(x, w2)).subs(D**2, 4*W**2*u**2 + delta**2)) == 0)

# the factorisation printed in the paper
F = u**2*w2*(W + r) - W*(w2 - vp2)**2
prod = sp.expand(sp.expand(F*F.subs(D, -D)).subs(D**2, 4*W**2*u**2 + delta**2))
target = W*r**2*u**2*(W + r)**2*(W - r)*(u**2 - r**2)
print("(3) F(D)F(-D) - W r^2 u^2 (W+r)^2 (W-r) (u^2-r^2) =",
      sp.simplify(prod - sp.expand(target)))
print("(4) F = 0 on the Petermann line u = r (D = 2Wu) :",
      sp.simplify(F.subs(D, 2*W*u).subs(r, u)))

# --- the withdrawn finding A9: the three readings, side by side ---
print("\n--- A9 withdrawal: what each reading of the printed quadratic gives at (v,w,u) = (3/10,1,1/2) ---")
v, w, uu = sp.Rational(3, 10), sp.Integer(1), sp.Rational(1, 2)
E0 = sp.sqrt((v + w)**2 - uu**2); Ep = sp.sqrt((w - v)**2 - uu**2)
Wv = (E0 + Ep)/2; vpv = (E0 - Ep)/2
r2 = sp.simplify(E0*Ep)                 # E0*Epi  ...  note r = sqrt(r2) in the paper
x = sp.symbols('x')
Q_paper  = x**2 - (2*Wv**2 - r2   + uu**2)*x + Wv**2*(Wv**2 - r2)    # r^2 = E0Epi   (the paper)
Q_double = x**2 - (2*Wv**2 - r2**2 + uu**2)*x + Wv**2*(Wv**2 - r2**2) # r := E0Epi and squared as well
fmt = lambda e: f"{float(sp.N(e)):+.6f}"
print("  W = w' =", sp.nsimplify(Wv), "  r = sqrt(E0Epi) =", sp.nsimplify(sp.sqrt(r2)), "  v'^2 =", sp.nsimplify(vpv**2))
print("  (1) paper: r = sqrt(E0Epi), roots w^2, v^2     ->",
      fmt(Q_paper.subs(x, 1)), fmt(Q_paper.subs(x, sp.Rational(9, 100))), "  (0, 0: the paper is right)")
print("  (2) wrong roots only: same Q at w'^2, v'^2      ->",
      fmt(Q_paper.subs(x, Wv**2)), fmt(Q_paper.subs(x, vpv**2)))
print("  (3) both wrong: r := E0Epi as well              ->",
      fmt(Q_double.subs(x, Wv**2)), fmt(Q_double.subs(x, vpv**2)),
      "  roots", [fmt(t) for t in sp.solve(Q_double, x)])
print("  and Q(W^2) = -u^2 W^2 =", fmt(-uu**2*Wv**2),
      "-- independent of r, so the w'^2 witness cannot discriminate (2) from (3);")
print("      only the v'^2 value does: -0.031515 under (2), +0.110914 under (3).")
