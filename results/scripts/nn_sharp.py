#!/usr/bin/env python3
"""Exact and numerical checks for the sharp non-normal offset constant.

Run: python3 nn_sharp.py. Only NumPy and SymPy are required.
"""
from __future__ import annotations

import numpy as np
import sympy as sp

np.set_printoptions(precision=12, suppress=True)


def n2(a: np.ndarray) -> float:
    return float(np.vdot(a, a).real)


def vec(a: np.ndarray) -> np.ndarray:
    return np.reshape(a, (-1,), order="F")


def unvec(a: np.ndarray, n: int) -> np.ndarray:
    return np.reshape(a, (n, n), order="F")


def gram_data(P, F, U):
    """Return H,a,T for the exact finite-dimensional Riesz formula.

    P=U J U^-1, selected eigenvectors first. Columns of T parametrize
    V={PXQ+QXP} by off-diagonal blocks in the U coordinates.
    """
    n = P.shape[0]
    k = int(round(np.trace(P).real))
    ell = n - k
    V = np.linalg.inv(U)
    u1, u2 = U[:, :k], U[:, k:]
    v1, v2 = V[:k, :], V[k:, :]
    G1 = u1.conj().T @ u1
    G2 = u2.conj().T @ u2
    G12 = u1.conj().T @ u2
    R1 = v1 @ v1.conj().T
    R2 = v2 @ v2.conj().T
    R21 = v1 @ v2.conj().T
    HAB = np.kron(R21.T, G12)
    H = np.block([
        [np.kron(R2.T, G1), HAB],
        [HAB.conj().T, np.kron(R1.T, G2)],
    ])
    M = v2 @ F @ u1
    N = v1 @ F @ u2
    a = np.r_[vec(M.conj().T), vec(N.conj().T)]

    # Independent column-by-column construction, in vec/Fortran order.
    cols = []
    for j in range(ell):
        for i in range(k):
            A = np.zeros((k, ell), complex)
            A[i, j] = 1
            cols.append(vec(u1 @ A @ v2))
    for j in range(k):
        for i in range(ell):
            B = np.zeros((ell, k), complex)
            B[i, j] = 1
            cols.append(vec(u2 @ B @ v1))
    T = np.stack(cols, axis=1)
    return H, a, T


def random_isometry(rng, n, m):
    q, _ = np.linalg.qr(rng.normal(size=(n, m)) + 1j * rng.normal(size=(n, m)))
    return q[:, :m]


def random_diagonalizer(rng, n):
    for _ in range(10000):
        U = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        if np.linalg.cond(U) < 25:
            return U
    raise RuntimeError("could not draw a conditioned diagonalizer")


def random_checks():
    rng = np.random.default_rng(20261123)
    max_H = max_a = max_attain = max_orth = max_2x2 = 0.0
    min_cauchy_slack = np.inf
    max_W_ratio = 0.0
    count = 0
    for n in range(3, 7):
        for k in range(1, n):
            for m in range(1, k + 1):
                for _ in range(3):
                    U = random_diagonalizer(rng, n)
                    V = np.linalg.inv(U)
                    J = np.diag([1] * k + [0] * (n - k)).astype(complex)
                    P = U @ J @ V
                    E = random_isometry(rng, n, m)
                    C = E.conj().T @ P @ E
                    D = C @ (np.eye(m) - C)
                    if np.linalg.matrix_rank(D, tol=1e-10) < m or np.linalg.cond(D) > 1e7:
                        continue
                    W = -np.linalg.inv(D)
                    F = E @ W @ E.conj().T
                    H, a, T = gram_data(P, F, U)
                    Hd = T.conj().T @ T
                    f = vec(F.conj().T)
                    ad = T.conj().T @ f
                    max_H = max(max_H, np.linalg.norm(H - Hd) / max(1, np.linalg.norm(Hd)))
                    max_a = max(max_a, np.linalg.norm(a - ad) / max(1, np.linalg.norm(ad)))
                    z = np.linalg.solve(H, a)
                    K = float(np.vdot(a, z).real)
                    X = unvec(T @ z, n)
                    Q = np.eye(n) - P
                    errors = [
                        abs(complex(np.trace(F @ X)) - K) / max(1, K),
                        abs(n2(X) - K) / max(1, K),
                        np.linalg.norm(P @ X @ P) + np.linalg.norm(Q @ X @ Q),
                        np.linalg.norm(T.conj().T @ (f - vec(X))) / max(1, K),
                    ]
                    max_attain = max(max_attain, *errors)
                    for _ in range(4):
                        zr = rng.normal(size=len(a)) + 1j * rng.normal(size=len(a))
                        den = float(np.vdot(zr, H @ zr).real)
                        ratio = abs(np.vdot(a, zr)) ** 2 / den
                        min_cauchy_slack = min(min_cauchy_slack, K - ratio)
                    max_W_ratio = max(max_W_ratio, K / n2(W))
                    count += 1

                    # A separately generated orthogonal projector: K=2S.
                    Uo = random_isometry(rng, n, n)
                    Po = Uo @ J @ Uo.conj().T
                    Co = E.conj().T @ Po @ E
                    Do = Co @ (np.eye(m) - Co)
                    if np.linalg.cond(Do) < 1e7:
                        Wo = -np.linalg.inv(Do)
                        Fo = E @ Wo @ E.conj().T
                        Ho, ao, _ = gram_data(Po, Fo, Uo)
                        Ko = float(np.vdot(ao, np.linalg.solve(Ho, ao)).real)
                        So = float(np.trace(np.linalg.inv(Do)).real)
                        max_orth = max(max_orth, abs(Ko - 2 * So) / max(1, 2 * So))

    # Real 2x2 closed formula versus general complex Gram computation.
    for c, b in [(0.2, 10.0), (0.2, 1.0), (0.37, 0.43), (0.73, -1.2), (0.5, 0.5)]:
        P = np.array([[c, b], [c * (1 - c) / b, 1 - c]], complex)
        E = np.array([[1.0], [0.0]], complex)
        C = E.conj().T @ P @ E
        W = -np.linalg.inv(C @ (np.eye(1) - C))
        F = E @ W @ E.conj().T
        U = np.array([[b, b], [1 - c, -c]], complex)
        H, a, _ = gram_data(P, F, U)
        K = float(np.vdot(a, np.linalg.solve(H, a)).real)
        t = c * (1 - c)
        Delta = 2 * b**4 + (2 * c - 1) ** 2 * b**2 + 2 * t**2
        Kclosed = (b**4 + t**2) / (t**2 * Delta)
        max_2x2 = max(max_2x2, abs(K - Kclosed) / Kclosed)

    print("1. seeded general-matrix checks")
    print(f"   valid random cases                        = {count}")
    print(f"   max relative Gram cross-check error       = {max_H:.3e}")
    print(f"   max relative functional cross-check error = {max_a:.3e}")
    print(f"   max attainment/projection error           = {max_attain:.3e}")
    print(f"   min(K-random_ratio) (must be nonnegative)  = {min_cauchy_slack:.3e}")
    print(f"   max K/||W||_F^2 (projection bound <=1)     = {max_W_ratio:.12f}")
    print(f"   max relative |K-2S| on orthogonal cases    = {max_orth:.3e}")
    print(f"   max relative 2x2 formula/Gram error        = {max_2x2:.3e}")
    assert count >= 45
    assert max_H < 1e-10 and max_a < 1e-10
    assert max_attain < 1e-8
    assert min_cauchy_slack >= -1e-8
    assert max_W_ratio <= 1 + 1e-10
    assert max_orth < 1e-9 and max_2x2 < 1e-10


def exact_checks():
    c, b = sp.symbols("c b", real=True)
    t = c * (1 - c)
    r = 2 * c - 1
    w = -1 / t
    P = sp.Matrix([[c, b], [t / b, 1 - c]])
    Q = sp.eye(2) - P
    F = sp.diag(w, 0)
    u, x, y = sp.symbols("u x y", complex=True)
    relation = b**2 * y + t * x + b * r * u

    print("\n2. exact real 2x2 calculations")
    print("   P^2-P =", sp.simplify(P * P - P))
    Xgeneral = sp.Matrix([[u, x], [y, -u]])
    l = sp.Matrix([[c / b, 1]])
    rr = sp.Matrix([[b], [1 - c]])
    assert sp.simplify((l * rr)[0] - 1) == 0
    scalar_PXP = sp.simplify((l * Xgeneral * rr)[0] * b)
    assert sp.simplify(scalar_PXP - relation) == 0
    assert sp.simplify(P * Xgeneral * P - (l * Xgeneral * rr)[0] * P) == sp.zeros(2)
    qrow = sp.Matrix([[(1 - c) / b, -1]])
    qcol = sp.Matrix([[b], [-c]])
    scalar_QXQ = sp.simplify((qrow * Xgeneral * qcol)[0] * b)
    assert sp.simplify(scalar_QXQ + relation) == 0
    assert sp.simplify(Q * Xgeneral * Q - (qrow * Xgeneral * qcol)[0] * Q) == sp.zeros(2)
    print("   P-off-diagonal condition: b^2*y+t*x+b*(2c-1)*u = 0 (exact)")

    den = b**4 + t**2
    Delta = 2 * b**4 + r**2 * b**2 + 2 * t**2
    xs = -r * t * b / den
    ys = -r * b**3 / den
    Xstar = sp.Matrix([[1, xs], [ys, -1]])
    assert sp.simplify(relation.subs({u: 1, x: xs, y: ys})) == 0
    Dmin = sp.factor(sum(z**2 for z in Xstar))  # real on this family
    assert sp.simplify(Dmin - Delta / den) == 0
    K = sp.factor(den / (t**2 * Delta))
    assert sp.simplify((w**2 / Dmin) - K) == 0
    print("   Delta =", Delta)
    print("   K =", K)
    print("   x_* =", xs)
    print("   y_* =", ys)
    print("   ||X_*||_F^2 =", sp.factor(Dmin))
    print("   Tr(F X_*) =", sp.simplify(sp.trace(F * Xstar)))

    # Independent symbolic Gram calculation, not just scalar minimization.
    U = sp.Matrix([[b, b], [1 - c, -c]])
    V = U.inv()
    u1, u2 = U[:, 0], U[:, 1]
    v1, v2 = V[0, :], V[1, :]
    G1 = sp.simplify((u1.T * u1)[0])
    G2 = sp.simplify((u2.T * u2)[0])
    G12 = sp.simplify((u1.T * u2)[0])
    R2 = sp.simplify((v2 * v2.T)[0])
    R1 = sp.simplify((v1 * v1.T)[0])
    R21 = sp.simplify((v1 * v2.T)[0])
    H = sp.Matrix([[R2 * G1, R21 * G12], [R21 * G12, R1 * G2]])
    M = sp.simplify((v2 * F * u1)[0])
    N = sp.simplify((v1 * F * u2)[0])
    av = sp.Matrix([M, N])
    Kgram = sp.factor((av.T * H.inv() * av)[0])
    assert sp.simplify(Kgram - K) == 0
    print("   independent 2x2 Gram formula equals K: exact")

    Korth = sp.simplify(K.subs(b, sp.sqrt(t)))
    assert sp.simplify(Korth - 2 / t) == 0
    assert sp.simplify((P - P.T).subs(b, sp.sqrt(t))) == sp.zeros(2)
    print("   orthogonal substitution b^2=t: K =", Korth, ", S =", 1 / t)

    # A1 and same-C/different-K, all with rational arithmetic.
    c0 = sp.Rational(1, 5)
    b0 = sp.Integer(10)
    subs0 = {c: c0, b: b0}
    P0 = sp.simplify(P.subs(subs0))
    F0 = sp.simplify(F.subs(subs0))
    K0 = sp.factor(K.subs(subs0))
    X0 = sp.simplify(Xstar.subs(subs0))
    Q0 = sp.eye(2) - P0
    assert P0 * P0 == P0 and P0 * X0 * P0 == sp.zeros(2) and Q0 * X0 * Q0 == sp.zeros(2)
    normX0 = sp.factor(sum(z**2 for z in X0))
    tau0 = sp.trace(F0 * X0)
    assert sp.factor(tau0**2 - K0 * normX0) == 0
    Xa1 = sp.Matrix([[1, 0], [sp.Rational(3, 50), -1]])
    ga1 = sp.factor(sum(z**2 for z in Xa1) / 2)
    sharp_a1 = sp.factor(2 * ga1 * K0)
    slack = sp.factor(sharp_a1 - sp.Rational(625, 16))
    utilization = sp.factor(sp.Rational(625, 16) / sharp_a1)
    old_a1 = sp.factor(4 * ga1 * sp.Rational(25, 4))
    assert old_a1 == sp.Rational(5009, 200)
    off0 = sp.factor(sp.trace((P0 * F0 * Q0).T * (P0 * F0 * Q0)) +
                     sp.trace((Q0 * F0 * P0).T * (Q0 * F0 * P0)))
    loose_a1 = sp.factor(2 * ga1 * off0)
    H0 = sp.simplify(H.subs(subs0))
    av0 = sp.simplify(av.subs(subs0))
    separate0 = sp.factor(av0[0]**2 / H0[0, 0] + av0[1]**2 / H0[1, 1])
    # Repeat that separate-projection computation in the original matrix basis.
    # phi and psi span {P A Q} and {Q B P}, respectively.
    phi = rr * qrow
    psi = qcol * l

    def one_separate(Z):
        Z0 = sp.simplify(Z.subs(subs0))
        F0star = F0  # real diagonal on this family
        return sp.factor(sp.trace(Z0.T * F0star)**2 / sp.trace(Z0.T * Z0))

    separate_original = sp.factor(one_separate(phi) + one_separate(psi))
    assert sp.simplify(separate_original - separate0) == 0
    print("\n3. A1 exact witness (c=1/5, b=10)")
    print("   K =", K0, "=", sp.N(K0, 20))
    print("   optimal X_* =", X0)
    print("   ||X_*||_F^2 =", normX0, "=", sp.N(normX0, 20))
    print("   equality |Tr(F X_*)|^2 = K||X_*||^2 =", sp.factor(tau0**2))
    print("   A1 g =", ga1, ", old 4gS =", old_a1)
    print("   A1 sharp 2gK =", sharp_a1, "=", sp.N(sharp_a1, 20))
    print("   sharp slack =", slack, "=", sp.N(slack, 16))
    print("   A1 utilization tau^2/(2gK) =", utilization, "=", sp.N(utilization, 20))
    print("   old off-block RHS =", loose_a1, "=", sp.N(loose_a1, 16))
    print("   false separate-projection K_sep =", separate0, "=", sp.N(separate0, 18))
    assert sp.simplify(separate0 - K0) != 0 and separate0 < K0

    print("\n4. C alone cannot determine the exact K")
    for bv in [sp.Rational(2, 5), sp.Integer(1), sp.Integer(10)]:
        Kb = sp.factor(K.subs({c: c0, b: bv}))
        Pb = sp.simplify(P.subs({c: c0, b: bv}))
        print(f"   b={bv}: C={Pb[0, 0]}, W={-1 / (c0 * (1 - c0))}, K={Kb} = {sp.N(Kb, 18)}")
    assert len({sp.simplify(K.subs({c: c0, b: bv})) for bv in [sp.Rational(2, 5), 1, 10]}) == 3
    print("   all three have identical C,W,F but three different sharp constants")
    print("   valid nonsharp C-only bound: K <= ||W||_F^2 =", sp.factor(w**2))
    print("   limit_{b->infinity} K =", sp.limit(K, b, sp.oo), "(this family only)")


if __name__ == "__main__":
    random_checks()
    exact_checks()
    print("\nALL CHECKS PASSED")
