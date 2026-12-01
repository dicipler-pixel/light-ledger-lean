"""Independent finite-dimensional checks of notes.md #4--#6.
Run from this member directory with python3 research/hou-zhao-floor/work/verify_dual.py.
The numerical primal/dual checks validate the algebra, not a universal lower bound.
"""
from fractions import Fraction
import numpy as np
from scipy.optimize import nnls, minimize, LinearConstraint


def symmetric_kernel(m, rng):
    k = (m + 1) // 2
    x = rng.dirichlet(np.ones(k))
    p = np.zeros(m)
    for i in range(k):
        if i == m - 1 - i:
            p[i] = x[i]
        else:
            p[i] = p[m - 1 - i] = x[i] / 2
    return p


def primal_and_dual(m, L, lam, ps):
    N = L * m
    R = len(ps)
    B = np.zeros((N, R * N))
    for q in range(N):
        for r, p in enumerate(ps):
            for i in range(m):
                j = q + i
                if j < N:
                    B[q, r * N + j] = lam[r] * p[i]
    # The covering is B f >= 0 after the constant boundary is folded away.
    def objective(f):
        return sum(lam[r] * np.sum((1 + f[r*N:(r+1)*N])**2)
                   for r in range(R))
    constraint = LinearConstraint(B, np.zeros(N), np.full(N, np.inf))
    starts = [np.zeros(R*N), np.full(R*N, 0.2)]
    solutions = [minimize(objective, x0, method="SLSQP",
                          constraints=[constraint],
                          options={"maxiter": 3000, "ftol": 1e-12})
                 for x0 in starts]
    primal = min(res.fun for res in solutions)

    # Scale each residual block by sqrt(lambda) for nonnegative least squares.
    E = np.zeros((R*N, N))
    target = np.zeros(R*N)
    for r, p in enumerate(ps):
        scale = np.sqrt(lam[r])
        target[r*N:(r+1)*N] = scale
        for q in range(N):
            for i in range(m):
                j = q + i
                if j < N:
                    E[r*N+j, q] = scale * p[i]
    y, _ = nnls(E, target, maxiter=10000)
    dual_D = np.sum((E @ y - target)**2)
    return primal, N - dual_D


def main():
    rng = np.random.default_rng(20261130)
    for m, L in [(2, 2), (3, 1), (4, 3), (5, 2), (6, 1)]:
        ps = [symmetric_kernel(m, rng), symmetric_kernel(m, rng)]
        lam = np.array([0.37, 0.63])
        primal, dual = primal_and_dual(m, L, lam, ps)
        assert abs(primal - dual) < 2e-6, (m, L, primal, dual)
        print(f"m={m} L={L}: primal S={primal:.10f}, dual S={dual:.10f}")

    p2 = np.array([0, 0, 1/2, 1/2, 0, 0])
    p4 = np.array([0, 1/4, 1/4, 1/4, 1/4, 0])
    p6 = np.full(6, 1/6)
    lam = np.array([1, 8, 27]) / 36
    ps = [p2, p4, p6]
    P = sum(lam[r] * np.dot(p, p) for r, p in enumerate(ps))
    Bbar = 0.0
    for r, p in enumerate(ps):
        F = np.cumsum(p)
        Bbar += lam[r] * np.sum((1 - F)**2)
    defect_bound = Bbar - (1-P)**2/(4*P)
    H = 3 - 4/(9*P)
    print(f"m=6 boxes: P={P:.12f}, Bbar={Bbar:.12f}")
    print(f"one-impulse D bound={defect_bound:.12f}, H={H:.12f}")
    assert P == float(Fraction(7, 36))
    assert Bbar == float(Fraction(13, 8))
    assert abs(defect_bound - float(Fraction(797, 1008))) < 1e-14
    assert abs(H - float(Fraction(5, 7))) < 1e-14


if __name__ == "__main__":
    main()
