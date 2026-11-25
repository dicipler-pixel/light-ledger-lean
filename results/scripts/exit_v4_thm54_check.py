"""Check the proof of Theorem 5.4(b) of "The Weight Between and the Exit Line" v4 exactly,
in the paper's own convention, and reproduce the reading that produced the withdrawn finding A9.

The paper (proof of Thm 5.4(b)) writes: "Put W = w' and r = sqrt(E0 E_pi), so that k' = r/W",
and then "Lemma 5.1 makes w^2 and v^2 the roots of x^2 - (2W^2 - r^2 + u^2) x + W^2 (W^2 - r^2) = 0".
So r is the SQUARE ROOT of E0*Epi, and the roots are w^2, v^2 (the opened hoppings).

Result: every step is an exact identity. The withdrawn finding A9 substituted r := E0*Epi and
evaluated the quadratic at w'^2, v'^2; both are misreadings, and its two numeric witnesses
(-0.031515 and -0.178356) are what that misreading computes.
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

# --- the withdrawn finding A9, reproduced ---
print("\n--- what A9 computed: r set to E0*Epi (not its square root), roots w'^2, v'^2 ---")
v, w, uu = sp.Rational(3, 10), sp.Integer(1), sp.Rational(1, 2)
E0 = sp.sqrt((v + w)**2 - uu**2); Ep = sp.sqrt((w - v)**2 - uu**2)
Wv = (E0 + Ep)/2; vpv = (E0 - Ep)/2
r2 = sp.simplify(E0*Ep); rv = sp.sqrt(r2)
print("W = w' =", sp.nsimplify(sp.simplify(Wv), [sp.sqrt(6)]), "  w'^2 =", sp.nsimplify(sp.simplify(Wv**2), [sp.sqrt(6)]))
print("r = sqrt(E0Epi) =", sp.nsimplify(sp.simplify(rv), [sp.sqrt(6)]), "  r^2 =", sp.nsimplify(sp.simplify(r2), [sp.sqrt(6)]))
print("v'^2 =", sp.nsimplify(sp.simplify(vpv**2), [sp.sqrt(6)]))
Q_A9 = x**2 - (2*Wv**2 - r2 + uu**2)*x + Wv**2*(Wv**2 - r2)
print("A9's Q at v'^2 =", sp.nsimplify(sp.simplify(Q_A9.subs(x, vpv**2)), [sp.sqrt(6)]),
      "  [A9 printed -0.031515]")
print("A9's Q at w'^2 =", sp.nsimplify(sp.simplify(Q_A9.subs(x, Wv**2)), [sp.sqrt(6)]),
      "  [A9 printed -0.178356]")
print("A9's Q at the paper's w^2 = 1 :", sp.nsimplify(sp.simplify(Q_A9.subs(x, 1)), [sp.sqrt(6)]))
Q_paper = x**2 - (2*Wv**2 - r2 + uu**2)*x + Wv**2*(Wv**2 - r2)   # identical coefficients, r^2 in both
print("the paper's Q has roots", sp.solve(sp.expand(Q_paper), x), "(these are w^2 and v^2)")
print("so the printed quadratic is (x - w^2)(x - v^2) with the paper's r; A9 used (x - w'^2)(x - v'^2)")
