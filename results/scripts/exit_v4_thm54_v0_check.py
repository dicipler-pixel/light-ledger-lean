"""Thm 5.4(b), proof gap at v = 0 (register entry A13).

The proof uses F(D)F(-D) = W r^2 u^2 (W+r)^2 (W-r)(u^2-r^2) and then "Since 0 < r < W and u > 0,
F(D)=0 forces u^2 = r^2".  At v = 0 the factor (W-r) vanishes, and F need not vanish.
"""
import sympy as sp

v, w, u = sp.symbols('v w u', positive=True)
E0 = sp.sqrt((v+w)**2 - u**2); Ep = sp.sqrt((w-v)**2 - u**2)
W = (E0 + Ep)/2; r = sp.sqrt(E0*Ep); vp = (E0 - Ep)/2
F = u**2*w**2*(W + r) - W*(w**2 - vp**2)**2

print("(1) W^2 - r^2 = ((E0-Ep)/2)^2 :", sp.simplify(W**2 - r**2 - ((E0-Ep)/2)**2))
print("    so W = r exactly when E0 = Ep, i.e. when 2vw = 0, i.e. when v = 0.")
inst = {v: 0, w: 1, u: sp.Rational(1, 2)}
print("(2) at (v,w,u) = (0,1,1/2):  r = W =", sp.nsimplify(r.subs(inst)),
      "   D = 1   F =", sp.nsimplify(F.subs(inst)), " = -sqrt(3)/4")
print("    F != 0 while F(D)F(-D) = 0 because W - r = 0: the step proves nothing there.")
print("(3) the repair, exact:  v=0  =>  F - E w^2 (2u^2 - w^2) =",
      sp.simplify(sp.expand(F.subs(v, 0) - sp.sqrt(w**2 - u**2)*w**2*(2*u**2 - w**2))))
print("    F = 0 iff u^2 = w^2/2 = r^2, which is the conclusion (b) needs at v = 0.")
print("(4) and (c) already proves it there: 2 arcsin(u/w) = pi/2 iff w^2 = 2u^2.")
