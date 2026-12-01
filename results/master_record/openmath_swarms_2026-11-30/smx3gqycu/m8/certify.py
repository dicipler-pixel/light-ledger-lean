"""Exact certification of an admissible system:  P, S (with dual KKT certificate),
a primal feasible w with energy exactly S, every covering inequality checked in
exact rational arithmetic, and ab = P*(m - 2*(N - S)).
"""
from fractions import Fraction as Fr
from qp import Afr, rz_exact, rz_float


def certify(comps, m, L, verbose=True):
    N = L * m
    n = N + 1
    # ---- rational kernels/weights, primal matrices
    G = [[Fr(0)] * n for _ in range(n)]
    bb = [Fr(0)] * n
    As = []
    for w, p in comps:
        A = Afr(p, m, N)
        As.append(A)
        for j in range(N):
            for q1 in range(n):
                a1 = A[j][q1]
                if a1:
                    bb[q1] += w * a1
                    for q2 in range(n):
                        a2 = A[j][q2]
                        if a2:
                            G[q1][q2] += w * a1 * a2 / 2
    zf, sol = rz_float([(float(w), [float(x) for x in p]) for w, p in comps], m, L)
    supp = [i for i in range(n) if sol[i] > 1e-9]
    # exact solve on support
    k = len(supp)
    M = [[G[i][j] for j in supp] + [bb[i]] for i in supp]
    for c in range(k):
        piv = next((r for r in range(c, k) if M[r][c] != 0), None)
        assert piv is not None, "singular"
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(k):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [M[r][t] - f * M[c][t] for t in range(k + 1)]
    y = [Fr(0)] * n
    for idx, i in enumerate(supp):
        y[i] = M[idx][k]
    # ---- KKT verification (exact)
    assert all(v >= 0 for v in y), "y not nonneg"
    for i in range(n):
        gi = sum(G[i][j] * y[j] for j in range(n)) - bb[i]
        assert gi >= 0, ("dual infeasible at", i)
        assert (y[i] == 0) or (gi == 0), "complementarity fails"
    # ---- primal:  w^r_j = (p^r * y)_j / 2 for j<N,  w^r_j = 1 for j>=N
    ws = []
    for w, p in comps:
        wr = []
        for j in range(N):
            cj = Fr(0)
            for i in range(m):
                q = j - i
                if 0 <= q <= N:
                    cj += p[i] * y[q]
            wr.append(cj / 2)
        ws.append(wr)

    def W(r, j):
        return Fr(1) if j >= N else ws[r][j]

    # covering, exact
    mincov = None
    for q in range(N + 1):
        s = Fr(0)
        for r, (w, p) in enumerate(comps):
            t = Fr(0)
            for i in range(m):
                t += p[i] * W(r, q + i)
            s += w * t
        assert s >= 1, ("covering fails at q", q, s)
        if mincov is None or s < mincov[0]:
            mincov = (s, q)
    energy = sum(w * sum(x * x for x in ws[r]) for r, (w, p) in enumerate(comps))
    R = rz_exact(comps, m, L)[0]
    S = N - R
    assert energy == S, (energy, S)
    P = sum(w * sum(x * x for x in p) for w, p in comps)
    ab = P * (m - 2 * R)
    if verbose:
        print("  m=%d L=%d N=%d" % (m, L, N))
        for r, (w, p) in enumerate(comps):
            print("   lam_%d = %s   p_%d = %s   (P_%d = %s)" % (
                r + 1, w, r + 1, [str(x) for x in p], r + 1,
                sum(x * x for x in p)))
        print("   y (dual, exact) =", [str(v) for v in y])
        print("   P = %s = %.12f" % (P, float(P)))
        print("   S = %s = %.12f   (N = %d, R_z = N-S = %s = %.12f)" % (
            S, float(S), N, R, float(R)))
        print("   min covering margin over q in [0,N]: %s at q=%d" % (mincov[0], mincov[1]))
        print("   ab = %s = %.12f   (8/9 = %.12f)" % (ab, float(ab), 8 / 9))
        print("   a = mP = %s = %.12f ; b = 1+2(S-N)/m = %s = %.12f ; a+b = %.12f" % (
            m * P, float(m * P), 1 + 2 * (S - N) / m, float(1 + 2 * (S - N) / m),
            float(m * P + 1 + 2 * (S - N) / m)))
    return ab, P, R, S, y
