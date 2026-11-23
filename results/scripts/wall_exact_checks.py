#!/usr/bin/env python3
"""Exact and numerical checks for Atlas B123--B124 / WPMK's sign wall.

Run: python3 nn_wall_checks.py
Only SymPy and NumPy are required. Every exact assertion is evaluated; no border
line or contour statement is inferred from a numerical scan.
"""
import numpy as np
import sympy as sp

I = sp.I
x, y, h = sp.symbols("x y h", real=True)
z0, w0 = sp.symbols("z w")  # independent complex coordinates


def rank_one_projector(z, w):
    u = sp.Matrix([1, z])
    v = sp.Matrix([1, w])
    d = 1 + z*w
    return u*v.T/d, u, v, d


def is_zero_matrix(a):
    return all(sp.simplify(sp.expand_complex(e)) == 0 for e in a)


def bilinear(a, b):
    return sp.simplify(sp.expand_complex(sp.re(sp.trace(a*b))/2))


Pzw, u, v, d = rank_one_projector(z0, w0)
assert is_zero_matrix(Pzw*Pzw-Pzw)
assert sp.simplify(sp.trace(Pzw)-1) == 0
Pz = sp.simplify(sp.diff(Pzw, z0))
Pw = sp.simplify(sp.diff(Pzw, w0))
assert is_zero_matrix(Pz*Pz)
assert is_zero_matrix(Pw*Pw)
assert sp.simplify(sp.trace(Pz*Pz)) == 0
assert sp.simplify(sp.trace(Pw*Pw)) == 0
assert sp.simplify(sp.trace(Pz*Pw)-1/d**2) == 0
print("chart: P^2=P, Tr(P)=1; P_z^2=P_w^2=0 (exact)")
print("Tr(P_z^2)=Tr(P_w^2)=0 and Tr(P_z P_w)=(1+zw)^-2 (exact)")
print("P_z =", Pz)

# Real chart and its two coordinate velocities, computed by the chain rule.
z = x + I*y
w = x + I*y**2
subs_zw = {z0: z, w0: w}
Px = (Pz+Pw).subs(subs_zw)
Py = (I*Pz+2*I*y*Pw).subs(subs_zw)
G0 = sp.Matrix(2, 2, lambda i, j: bilinear(
    (Px if i == 0 else Py).subs(x, 0),
    (Px if j == 0 else Py).subs(x, 0)))
expected_G0 = sp.diag(1, -2*y)/(1-y**3)**2
assert is_zero_matrix(G0-expected_G0)
assert sp.simplify(G0.det()-(-2*y)/(1-y**3)**4) == 0
print("g(0,y) =", expected_G0, "; det =", sp.factor(G0.det()))

# Full box metric. Since P_x=P_z+P_w and P_y=iP_z+2iyP_w,
# Tr(P_x^2)=2/d^2, Tr(P_xP_y)=i(1+2y)/d^2, Tr(P_y^2)=-4y/d^2.
delta = 1+x**2-y**3                 # Re(d)
beta = x*y*(1+y)                    # Im(d)
Dcal = delta**2+beta**2             # |d|^2
Dcal_expanded = (1-y**3)**2+x**2*(x**2+y**4+y**2+2)
assert sp.expand(Dcal-Dcal_expanded) == 0
a_metric = (delta**2-beta**2)/Dcal**2       # Re(d^-2)
b_metric = x*y*(1+y)*(1+2*y)*delta/Dcal**2  # -(1+2y)Im(d^-2)/2
Gfull = sp.Matrix([[a_metric, b_metric], [b_metric, -2*y*a_metric]])
assert is_zero_matrix(Gfull.subs(x, 0)-expected_G0)
poly_A = x**4+2*x**2*y**5+4*x**2*y**4+2*x**2+y**6-2*y**3+1
poly_B = 2*x**4-3*x**2*y**3+2*x**2*y**2+x**2*y+4*x**2+2*y**6-4*y**3+2
det_full = sp.expand(Gfull.det())
det_factored = -y*poly_A*poly_B/Dcal**4
assert sp.expand(det_full-det_factored) == 0
# For |x|,|y|<1/4 these rigorous termwise lower bounds apply.
bound_A = sp.Rational(7935, 8192)   # 1-2*(1/4)^3-2*(1/4)^2*(1/4)^5
bound_B = sp.Rational(1965, 1024)   # 2-4*(1/4)^3-3*(1/4)^5-(1/4)^3
assert bound_A > sp.Rational(24, 25) and bound_B > sp.Rational(19, 10)
# Also delta>63/64 and |beta|<5/64, hence delta^2-beta^2>493/512.
# Consequently g_xx=Re(d^-2)>0 throughout the box.
assert sp.Rational(63, 64)**2-sp.Rational(5, 64)**2 == sp.Rational(493, 512)
print("full metric = [[Re(d^-2), b], [b, -2y Re(d^-2)]],",
      "b=x*y*(1+y)*(1+2y)*Re(d)/|d|^4")
print("box bounds: Re(d)^2-Im(d)^2>", sp.Rational(493, 512),
      ", hence g_xx>0")
print("det g = -y*A*B/|d|^8; in box A>", bound_A,
      "and B>", bound_B, ", so sign(det g)=sign(-y)")

# On the wall z=w=x. D=P_y=iP_z has an entirely explicit matrix form.
D = sp.simplify((I*Pz).subs({z0: x, w0: x}))
D_expected = I*sp.Matrix([[-x, -x**2], [1, x]])/(1+x**2)**2
assert is_zero_matrix(D-D_expected)
Pwall = sp.simplify(Pzw.subs({z0: x, w0: x}))
assert is_zero_matrix(Pwall*D+D*Pwall-D)
assert is_zero_matrix(D*D)
assert sp.simplify(sp.trace(D)) == 0 and sp.simplify(D.det()) == 0
assert not is_zero_matrix(D-D.conjugate().T)
fro2_D = sp.simplify(sp.trace(D.conjugate().T*D))
assert sp.simplify(fro2_D-1/(1+x**2)**2) == 0
assert bilinear(D, D) == 0
D_at_zero = sp.simplify(D.subs(x, 0))
assert D_at_zero == sp.Matrix([[0, 0], [I, 0]])
print("wall null tangent D=P_y|_{y=0} =", D_expected)
print("D^2=0, D(0,0)=[[0,0],[I,0]], ||D||_F^2=", fro2_D,
      ", q(D)=0, D != D^dagger")

# The full two-parameter restricted form on the wall is diag((1+x^2)^-2,0).
Px_wall = sp.simplify((Pz+Pw).subs({z0: x, w0: x}))
Gwall = sp.Matrix([[bilinear(Px_wall, Px_wall), bilinear(Px_wall, D)],
                   [bilinear(D, Px_wall), bilinear(D, D)]])
expected_Gwall = sp.diag(1/(1+x**2)**2, 0)
assert is_zero_matrix(Gwall-expected_Gwall)
print("g(x,0) =", expected_Gwall)

# If w=conj(z), P=u u^dagger/(1+|z|^2); conversely range(P)=range(P^dagger)
# forces (1,conj(w)) parallel to (1,z), hence w=conj(z). Here that equation is
# y(y+1)=0. Check both roots directly, and the residual formula.
Pchart = Pzw.subs(subs_zw)
dchart = d.subs(subs_zw)
hermitian_defect = sp.simplify((Pchart-Pchart.conjugate().T)[0, 0])
assert sp.simplify(hermitian_defect-(-2*I*x*y*(y+1)/(dchart*sp.conjugate(dchart)))) == 0
for root in (0, -1):
    assert is_zero_matrix((Pchart-Pchart.conjugate().T).subs(y, root))
print("self-adjoint locus: w=conj(z) iff y(y+1)=0; roots 0,-1; box leaves only y=0")

# H = lambda P + mu(I-P) and the exact spectral quantities.
lam = 2+y/10
mu = 5+y/5
gap = sp.simplify(mu-lam)
assert gap == 3+y/10
assert sp.simplify(gap.subs(y, sp.Rational(1, 10))) == sp.Rational(301, 100)
# Check the resolvent identity from P^2=P, with no Hermitian assumption.
zeta, ell, em = sp.symbols("zeta ell em")
H_generic = ell*Pzw+em*(sp.eye(2)-Pzw)
R_identity = (Pzw/(zeta-ell)+(sp.eye(2)-Pzw)/(zeta-em))
assert is_zero_matrix(R_identity*(zeta*sp.eye(2)-H_generic)-sp.eye(2))
assert sp.simplify(sp.trace(R_identity)-1/(zeta-ell)-1/(zeta-em)) == 0
assert sp.simplify(sp.diff(sp.log(lam), y)-1/(20+y)) == 0
print("eigenvalue gap =", gap, "; at y=1/10 =", gap.subs(y, sp.Rational(1, 10)))
assert sp.simplify((3+y/10-sp.Rational(119, 40)).subs(y, sp.Rational(-1, 4))) == 0
print("in the open box: gap>119/40")
print("circle |xi-2|=2/5: |lambda-2|=|y|/10<1/40, |mu-2|=3+y/5>59/20")
print("hence N=1 and Z=log(lambda), dZ/dy=1/(20+y); exact residue argument in report")

# Exact overlap formula on x=0, including the printed rational witness.
P_x0 = sp.simplify(Pchart.subs(x, 0))
overlap = sp.simplify(sp.expand_complex(sp.re(sp.trace(
    P_x0*Pchart.subs({x: 0, y: y+h}))))-1)
overlap_expected = h**2*(2*y+h)/((1-y**3)*(1-(y+h)**3))
assert sp.simplify(overlap-overlap_expected) == 0
witness = sp.simplify(overlap_expected.subs({y: sp.Rational(-1, 10), h: sp.Rational(1, 4)}))
assert witness == sp.Rational(25000, 7980973)
print("Re Tr[P(0,y)P(0,y+h)]-1 =", overlap_expected)
print("witness y=-1/10,h=1/4:", witness, "=", sp.N(witness, 16))

# General tangent signature. In P=diag(I_k,0), D=[[0,X],[Y,0]] and
# q(D)=Re Tr(XY)=Tr(AC-BD) for X=A+iB, Y=C+iD. Each (A_j,C_j) plane
# has Gram [[0,1/2],[1/2,0]], each (B_j,D_j) plane has its negative.
def tangent_gram(n, k):
    basis = []
    for i in range(k):
        for j in range(k, n):
            for a in (1, 1j):
                mat = np.zeros((n, n), complex)
                mat[i, j] = a
                basis.append(mat)
    for i in range(k, n):
        for j in range(k):
            for a in (1, 1j):
                mat = np.zeros((n, n), complex)
                mat[i, j] = a
                basis.append(mat)
    p = np.diag([1]*k+[0]*(n-k)).astype(complex)
    for mat in basis:
        assert np.array_equal(p@mat+mat@p, mat)
    gram = np.array([[np.real(np.trace(a@b))/2 for b in basis] for a in basis])
    return gram

for n, k in [(2, 1), (3, 1), (4, 2), (5, 2), (6, 3)]:
    gram = tangent_gram(n, k)
    eig = np.linalg.eigvalsh(gram)
    expected = 2*k*(n-k)
    inertia = (int(np.sum(eig > 1e-12)), int(np.sum(eig < -1e-12)), int(np.sum(abs(eig) <= 1e-12)))
    assert inertia == (expected, expected, 0)
    assert np.allclose(np.sort(abs(eig)), 0.5, atol=1e-13, rtol=0)
    print(f"signature n={n},k={k}: {inertia}, |eigenvalues| all 1/2")

# A null tangent need not be nilpotent in general: q=0 but D^2=iI here.
Dnon = sp.Matrix([[0, 1], [I, 0]])
assert bilinear(Dnon, Dnon) == 0 and Dnon**2 == I*sp.eye(2)
print("qualification: D=[[0,1],[I,0]] is q-null but D^2=I*i, not nilpotent")

# Matrix-definition numerical cross-checks (the exact assertions above are primary).
def pnum(xv, yv):
    zv = xv+1j*yv
    wv = xv+1j*yv**2
    return np.array([[1, wv], [zv, zv*wv]], complex)/(1+zv*wv)

max_metric_error = 0.0
for xv, yv in [(0.0, -0.1), (0.0, 0.0), (0.0, 0.1)]:
    hh = 1e-5
    dx = (pnum(xv+hh, yv)-pnum(xv-hh, yv))/(2*hh)
    dy = (pnum(xv, yv+hh)-pnum(xv, yv-hh))/(2*hh)
    gn = np.array([[np.real(np.trace(a@b))/2 for b in (dx, dy)] for a in (dx, dy)])
    ge = np.array(G0.subs({x: xv, y: yv}), float)
    max_metric_error = max(max_metric_error, float(np.max(abs(gn-ge))))
print("max |finite-difference g - exact g| on x=0 samples:", max_metric_error)
assert max_metric_error < 2e-9

# The resolvent trace is computed from H itself, not by diagonalizing it.
def contour_numeric(xv, yv, npt=16384):
    pp = pnum(xv, yv)
    lav, muv = 2+yv/10, 5+yv/5
    hh = lav*pp+muv*(np.eye(2)-pp)
    theta = np.arange(npt)*(2*np.pi/npt)
    xi = 2+0.4*np.exp(1j*theta)
    dxi = 0.4j*np.exp(1j*theta)
    tr_resolvent = np.empty(npt, complex)
    for j, xij in enumerate(xi):
        aa = xij*np.eye(2)-hh
        tr_resolvent[j] = np.trace(aa)/(aa[0, 0]*aa[1, 1]-aa[0, 1]*aa[1, 0])
    # dtheta=2*pi/npt cancels the 2*pi in 1/(2*pi*i).
    factor = dxi/(1j*npt)
    nn = np.sum(tr_resolvent*factor)
    zz = np.sum(np.log(xi)*tr_resolvent*factor)
    return nn, zz

max_n_error = max_z_error = 0.0
for xv, yv in [(0.07, -0.1), (-0.11, 0.0), (0.13, 0.1)]:
    nn, zz = contour_numeric(xv, yv)
    ne = abs(nn-1)
    ze = abs(zz-np.log(2+yv/10))
    max_n_error, max_z_error = max(max_n_error, ne), max(max_z_error, ze)
    print(f"contour x={xv:.2f},y={yv:.2f}: N={nn:.16g}, Z={zz:.16g}")
print("max contour errors: |N-1| =", max_n_error, ", |Z-log(lambda)| =", max_z_error)
assert max_n_error < 1e-12 and max_z_error < 1e-12

# B123's separate negative-direction overlap witness: overlap=cosh(t)^2.
AA = np.array([[0., -1.], [-1., 0.]])
p0 = np.diag([1., 0.])
d0 = AA@p0-p0@AA
assert np.allclose(d0@d0, -np.eye(2))
for tv in (0.1, 0.4):
    ee = np.cosh(tv)*np.eye(2)+np.sinh(tv)*AA
    pt = ee@p0@np.linalg.inv(ee)
    ov = np.real(np.trace(p0@pt))
    assert abs(ov-np.cosh(tv)**2) < 1e-14
    print(f"B123 witness t={tv}: overlap={ov:.12f}, exact cosh(t)^2")
print("ALL CHECKS PASSED")
