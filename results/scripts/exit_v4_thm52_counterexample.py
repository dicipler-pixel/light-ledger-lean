#!/usr/bin/env python3
"""A15 / P4 reproducer: dropping Thm 5.2's second hypothesis does not force [C_R,T_R] != 0.

The paper's sentence (applied .tex, line 256 of md5 cd444596) says that without nearest-cell
hopping "[P,T]=0 survives but T no longer splits at the cut, and [C_R,T_R] need no longer
vanish".  This script exhibits the family h_t = e_t q with e_t = 3 + t(z+z^-1) and the
footnote's q, in exact sympy arithmetic, and reports

  * [P,T] = 0 on every interior entry, for t = 0, 1/2, 1   (h_t^2 = e_t^2 I throughout),
  * [C_R,T_R]_(1,b),(2,b) = 25t/32 (25/32, 25/64, 0),
  * at t = 0 the crossing weight T_(-1,a),(1,b) = 15/8, so T does not split,
  * yet [C_R,T_R] = 0 identically there.

Usage:  python3 results/scripts/exit_v4_thm52_counterexample.py     (exact; a few seconds)
By-product of the check swarm (member m5); re-derived independently here.
"""
import sympy as sp

q0 = sp.Matrix([[3*sp.I/4, 0], [0, -3*sp.I/4]])       # displacement 0
qp = sp.Matrix([[0, sp.Rational(5,4)], [0, 0]])        # (c+2,a) <- (c,b)
qm = sp.Matrix([[0, 0], [sp.Rational(5,4), 0]])        # (c,a)  <- (c+2,b)
blk = lambda d: {0: q0, 2: qp, -2: qm}.get(d, sp.zeros(2,2))

def build(t, n=30):
    """Exact building blocks on a 2n-cell window; interior entries are the infinite-lattice ones."""
    cells = list(range(-n, n))
    idx = {(c, a): 2*(c + n) + a for c in cells for a in (0, 1)}
    N = 2*len(cells)
    W = lambda d: {0: 3, 1: t, -1: t}.get(d, 0)        # e_t = 3 + t(z + z^-1)
    H = sp.zeros(N, N); T = sp.zeros(N, N); P = sp.zeros(N, N)
    for (c, a), i in idx.items():
        for (d, b), j in idx.items():
            H[i, j] = sum(W(e1)*blk(d - c - e1)[a, b] for e1 in (0, 1, -1))
            T[i, j] = H[i, j]*sp.Rational(c + d + 1, 2)   # T_ij = (1/2)(x_i+x_j+1)H_ij
            P[i, j] = (sp.Rational(1, 2) - q0[a, b]/2) if (c == d and a == b) else -blk(d - c)[a, b]/2
    return cells, idx, H, T, P

def run(t):
    cells, idx, H, T, P = build(t)
    pt = P*T - T*P
    # [P,T] must vanish on interior entries (edges are the finite window)
    bad = [(c, d) for c in cells for d in cells if abs(c) < 20 and abs(d) < 20
           for a in (0, 1) for b in (0, 1) if sp.simplify(pt[idx[c, a], idx[d, b]]) != 0]
    cross = [((c, d), sp.simplify(T[idx[c, a], idx[d, b]]))
             for (c, a) in idx for (d, b) in idx if c < 0 <= d and T[idx[c, a], idx[d, b]] != 0]
    R = [(c, a) for c in cells if c >= 0 for a in (0, 1)]
    CR = sp.Matrix(len(R), len(R), lambda r, s: P[idx[R[r]], idx[R[s]]])
    TR = sp.Matrix(len(R), len(R), lambda r, s: T[idx[R[r]], idx[R[s]]])
    com = sp.expand(CR*TR - TR*CR)
    nz = [(R[r], R[s], sp.simplify(com[r, s])) for r in range(len(R)) for s in range(len(R))
          if sp.simplify(com[r, s]) != 0 and R[r][0] <= 6 and R[s][0] <= 6]
    print(f"t = {t}:  [P,T] zero on every interior entry: {not bad}"
          f"   crossing T entries (c<0<=d): {len(cross)}  e.g. {cross[:2]}")
    print(f"        interior [C_R,T_R]: {nz if nz else 'identically zero'}")

for t in (1, sp.Rational(1, 2), 0):
    run(t)
print()
print("Symbol check: q(k)^2 = I with q = [[3i/4, (5/4)z^2],[(5/4)z^-2, -3i/4]]:",
      sp.simplify((lambda z: sp.Matrix([[3*sp.I/4, sp.Rational(5,4)*z**2],
                                        [sp.Rational(5,4)*z**-2, -3*sp.I/4]]))(sp.Symbol('z'))**2 - sp.eye(2)))
print("So h_t = e_t q has h_t^2 = e_t^2 I; E = e_t = 3 + 2 cos k >= 1; P = (I-q)/2 independent of t.")
