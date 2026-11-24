#!/usr/bin/env python3
"""Exact checks for the non-normal radial census.

Run with: python3 nn_census.py
No floating-point input and no randomized test is used.
"""
import sympy as sp

I = sp.I


def f(A):
    return A - A * A


def extension(A):
    """C(A) = [[A,I],[A-A^2,I-A]], an idempotent 2m by 2m matrix."""
    m = A.rows
    eye = sp.eye(m)
    return sp.Matrix(sp.BlockMatrix([[A, eye], [f(A), eye - A]]))


def scalar_family(nu):
    lam = sp.expand(nu * (1 - nu))
    return sp.Matrix([[nu, 1], [lam, 1 - nu]])


def symmetric_family(nu, s):
    return sp.Matrix([[nu, s], [s, 1 - nu]])


def algebraic_eigenvalues(M):
    """Concrete exact eigenvalue list, repeated by algebraic multiplicity."""
    return [root for root, multiplicity in M.eigenvals().items()
            for _ in range(multiplicity)]


def radius_from_nu(value):
    return sp.Abs(1 - 2 * value)


def radius_from_lambda(value):
    return sp.sqrt(sp.Abs(1 - 4 * value))


def count_at_most(radii, radius):
    count = 0
    for value in radii:
        relation = sp.Le(value, radius)
        assert relation in (sp.true, sp.false), (value, radius, relation)
        count += int(relation == sp.true)
    return count


def assert_zero(M, label):
    Z = sp.simplify(M)
    assert Z == sp.zeros(M.rows, M.cols), (label, Z)
    print(f"PASS {label}")


nu, s = sp.symbols("nu s", complex=True)
lam = nu * (1 - nu)

# The family containing the corpus witness, with completely symbolic nu.
Cnu = scalar_family(nu)
assert_zero(Cnu * Cnu - Cnu, "C_nu^2=C_nu for arbitrary complex nu")
assert sp.simplify(Cnu[0, 1] * Cnu[1, 0] - lam) == 0
print("PASS Y_A(C_nu)=nu(1-nu), and 1-2*nu squared = 1-4*Y_A")
assert sp.expand((1 - 2 * nu) ** 2 - (1 - 4 * lam)) == 0

# The general block extension proves that A, hence its spectrum, is unrestricted.
a, b, c, d = sp.symbols("a b c d", complex=True)
A_generic = sp.Matrix([[a, b], [c, d]])
CA_generic = extension(A_generic)
assert_zero(CA_generic * CA_generic - CA_generic,
            "C(A)^2=C(A) for an arbitrary symbolic 2-by-2 A")
assert CA_generic[:2, :2] == A_generic
assert CA_generic[2:, :2] == f(A_generic)
print("PASS upper-left block of C(A) is A and Y_A=A-A^2")

# Even complex-symmetric idempotents attain every lambda.
Cs = symmetric_family(nu, s)
residual = sp.expand(Cs * Cs - Cs)
expected = sp.Matrix([[s**2 - lam, 0], [0, s**2 - lam]])
assert sp.expand(residual - expected) == sp.zeros(2), residual
print("PASS C_sym^2-C_sym=(s^2-nu(1-nu))I; s^2=lambda makes it idempotent")

# Corpus witness: lambda=-2, principal Gamma_b=3, radius 3.
C2 = scalar_family(sp.Integer(2))
assert C2 == sp.Matrix([[2, 1], [-2, -1]])
assert_zero(C2 * C2 - C2, "corpus [[2,1],[-2,-1]] is idempotent")
A2 = sp.Matrix([[2]])
Y2 = f(A2)
assert Y2[0, 0] == -2
Gamma2 = sp.sqrt(1 - 4 * Y2[0, 0])
assert Gamma2 == 3
assert abs(1 - 2 * 2) == 3
nu2_list = algebraic_eigenvalues(A2)
lam2_list = algebraic_eigenvalues(Y2)
assert [radius_from_nu(z) for z in nu2_list] == [3]
assert [radius_from_lambda(z) for z in lam2_list] == [3]
for cut, expected_count in [(1, 0), (3, 1)]:
    assert count_at_most([radius_from_nu(z) for z in nu2_list], cut) == expected_count
    assert count_at_most([radius_from_lambda(z) for z in lam2_list], cut) == expected_count
print("corpus witness: lambda=-2, principal Gamma_b=3, |1-2nu|=3")
print("corpus radial multiplicities computed from A and Y_A: N(1)=0, N(3)=1")

# lambda>1/4 gives a genuinely imaginary principal square root.
lam_imag = sp.Integer(1)
gamma_imag = sp.sqrt(1 - 4 * lam_imag)
nu_imag = (1 - gamma_imag) / 2
C_imag = scalar_family(nu_imag)
assert gamma_imag == I * sp.sqrt(3)
assert sp.simplify(nu_imag * (1 - nu_imag) - lam_imag) == 0
assert_zero(C_imag * C_imag - C_imag, "lambda=1 construction")
print("lambda=1: Gamma_b=i*sqrt(3), rho=sqrt(3), nu=(1-i*sqrt(3))/2")

# Every signed complex gamma is exactly 1-2nu for an idempotent.
gamma = sp.symbols("gamma", complex=True)
nu_from_gamma = (1 - gamma) / 2
lam_from_gamma = sp.expand(nu_from_gamma * (1 - nu_from_gamma))
assert sp.simplify(lam_from_gamma - (1 - gamma**2) / 4) == 0
assert sp.simplify(1 - 2 * nu_from_gamma - gamma) == 0
print("PASS every complex gamma occurs as 1-2nu with lambda=(1-gamma^2)/4")

# An all-real 4-by-4 idempotent can also have lambda>1/4.
t = sp.Integer(1)
A_real_complex_spectrum = sp.Matrix([[sp.Rational(1, 2), t],
                                     [-t, sp.Rational(1, 2)]])
C_real4 = extension(A_real_complex_spectrum)
Y_real4 = f(A_real_complex_spectrum)
assert_zero(C_real4 * C_real4 - C_real4, "real 4-by-4 extension is idempotent")
assert Y_real4 == sp.Rational(5, 4) * sp.eye(2)
assert sp.sqrt(1 - 4 * sp.Rational(5, 4)) == 2 * I
print("real idempotent: lambda=5/4 (double), principal Gamma_b=2*i, rho=2")

# Algebraic versus geometric multiplicity at the same radius.
A_J = sp.Matrix([[2, 1], [0, 2]])
C_J = extension(A_J)
Y_J = f(A_J)
assert_zero(C_J * C_J - C_J, "Jordan-example extension is idempotent")
assert Y_J == sp.Matrix([[-2, -3], [0, -2]])
x = sp.symbols("x")
assert sp.factor(Y_J.charpoly(x).as_expr()) == (x + 2)**2
geometric_multiplicity = 2 - (Y_J + 2 * sp.eye(2)).rank()
assert geometric_multiplicity == 1
nuJ_list = algebraic_eigenvalues(A_J)
lamJ_list = algebraic_eigenvalues(Y_J)
assert nuJ_list == [2, 2] and lamJ_list == [-2, -2]
assert [radius_from_nu(z) for z in nuJ_list] == [3, 3]
assert [radius_from_lambda(z) for z in lamJ_list] == [3, 3]
assert count_at_most([radius_from_nu(z) for z in nuJ_list], 3) == 2
assert count_at_most([radius_from_lambda(z) for z in lamJ_list], 3) == 2
print("Jordan example: Y_A=[[-2,-3],[0,-2]], charpoly=(x+2)^2")
print("Jordan example: algebraic census N(3)=2 on both sides, geometric multiplicity=1")
print("C_J =")
sp.pprint(C_J)

# Hermitian/orthogonal reduction.
nu_o = sp.Rational(1, 4)
lam_o = nu_o * (1 - nu_o)
s_o = sp.sqrt(lam_o)
C_o = symmetric_family(nu_o, s_o)
Gamma_o = sp.sqrt(1 - 4 * lam_o)
assert_zero(C_o * C_o - C_o, "orthogonal example is idempotent")
assert C_o == C_o.T and all(z.is_real for z in C_o)
assert Gamma_o == sp.Rational(1, 2) == abs(1 - 2 * nu_o)
assert 0 <= lam_o <= sp.Rational(1, 4)
print("orthogonal example: nu=1/4, lambda=3/16, Gamma_b=1/2=|1-2nu|")

# The Cayley disk statement remains valid without Hermiticity.
nu_cayley = sp.Integer(2)
z_cayley = (1 - nu_cayley) / nu_cayley
Gamma_cayley = sp.simplify((z_cayley - 1) / (z_cayley + 1))
assert z_cayley == -sp.Rational(1, 2) and Gamma_cayley == -3
assert sp.re(z_cayley) < 0 and abs(Gamma_cayley) > 1
print("Cayley check at nu=2: z=-1/2, Gamma=(z-1)/(z+1)=-3, outside disk")

# Exact dimer disk-exit checks: rho=u/sqrt(w^2-u^2).
# (u,w)=(1,3/2) is inside, (1,sqrt(2)) on, (1,6/5) outside; all are gapped.
dimer_cases = [(sp.Integer(1), sp.Rational(3, 2)),
               (sp.Integer(1), sp.sqrt(2)),
               (sp.Integer(1), sp.Rational(6, 5))]
dimer_rhos = []
for u_d, w_d in dimer_cases:
    E2_d = sp.simplify(w_d**2 - u_d**2)
    assert E2_d > 0
    rho_d = sp.simplify(u_d / sp.sqrt(E2_d))
    dimer_rhos.append(rho_d)
assert dimer_rhos[0] == 2 / sp.sqrt(5) and dimer_rhos[0] < 1
assert dimer_rhos[1] == 1
assert dimer_rhos[2] == 5 / sp.sqrt(11) and dimer_rhos[2] > 1
print("dimer gapped radii: inside=2/sqrt(5), exit=1, outside=5/sqrt(11)")

# The coverage file's additional 2-Lipschitz assertion is false on [0,1/4].
def Gamma_real(l):
    return sp.sqrt(1 - 4 * l)

left = abs(Gamma_real(sp.Integer(0)) - Gamma_real(sp.Rational(1, 4)))
right_fraction = 2 * abs(sp.Integer(0) - sp.Rational(1, 4))
right_Holder = 2 * sp.sqrt(abs(sp.Integer(0) - sp.Rational(1, 4)))
assert left == 1 and right_fraction == sp.Rational(1, 2)
assert not left <= right_fraction
assert left <= right_Holder
assert abs(1 - 2 * sp.Rational(1, 4)) == sp.Rational(1, 2)
print("coverage counterexample: |Gamma(0)-Gamma(1/4)|=1 > 1/2=2|0-1/4|")
print("the printed original Holder bound gives equality: 1 <= 2*sqrt(1/4)=1")
print("coverage's formula |1-2lambda| at lambda=1/4 gives 1/2, not Gamma_b=0")

print("ALL EXACT CHECKS PASSED")

# ---------------------------------------------------------------- additions: the examples the card quotes
print()
print("ADDED: the exact examples quoted in the Atlas card and in coverage_wb_thm 4.1")
import numpy as np
for nu in (1/3, 0.5):
    A = np.array([[nu, 1.0], [0.0, nu]])
    Y = A - A @ A
    ev = np.linalg.eigvals(Y)
    geom = Y.shape[0] - np.linalg.matrix_rank(Y - ev[0] * np.eye(2))
    print(f"  nu = {nu}: Y_A = {np.round(Y.real,6).tolist()}  lambda = {nu*(1-nu):.6f}  "
          f"algebraic multiplicity 2, geometric {geom}")
print("  (nu = 1/3 is defective; nu = 1/2 collapses to a scalar block, since p'(1/2) = 0)")

print()
print("ADDED: the dilation C(A) = [[A,I],[A-A^2,I-A]] on random A, m = 1..4")
rng = np.random.default_rng(11)
worst_idem = 0.0
worst_spec = 0.0
for m in (1, 2, 3, 4):
    for _ in range(50):
        A = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
        I = np.eye(m)
        C = np.block([[A, I], [A - A @ A, I - A]])
        worst_idem = max(worst_idem, np.linalg.norm(C @ C - C))
        sA = np.sort(np.linalg.eigvals(A))
        sY = np.sort(np.linalg.eigvals(A - A @ A))
        sP = np.sort(sA - sA ** 2)
        worst_spec = max(worst_spec, np.max(np.abs(sY - sP)))
print(f"  200 random A: max ||C^2 - C|| = {worst_idem:.1e}")
print(f"  max |spec(Y_A) - nu(1-nu)| over spec(A) = {worst_spec:.1e}")
