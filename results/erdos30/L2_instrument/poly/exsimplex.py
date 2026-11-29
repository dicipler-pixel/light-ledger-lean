#!/usr/bin/env python3
"""Exact primal simplex for the certificate (u-)LP.

   min  F . u     subject to   Q(n) >= 1,  n = 1..k,   Q(x) = sum_{j=1}^m u_j (x)_j

with u free.  Its optimal value is M*(m); the certificate value is 1 - M*(m).
For a basis T of m tight nodes (B = A_T, A[n][j] = (n)_j):
    u = B^{-1} 1,  Q(n) = A_n . u,  y = B^{-T} F.
u is primal feasible iff Q(n) >= 1 for all n; it is optimal iff moreover y >= 0.

For ODD m the basis T0 = {1,...,m} is primal feasible, because
P(x) = prod_{i=1}^m (i-x)/m! has P(0)=1, P|{1..m}=0 and P(n) < 0 for n > m.
So the primal simplex works from that start with no Phase 1.

At the optimum the SAME basis yields the dual witness y >= 0 with
sum_n y_n = F.u = M*(m) (complementary slackness), so one solve gives both
the degree-m certificate P = 1 - Q and the degree-m obstruction measure y.
"""
from fractions import Fraction
from lpcore import falling, solve_frac, matrix_F, q_values


def exact_uLP(F, k, m, T0=None, maxit=4000, verbose=False):
    if T0 is None:
        assert m % 2 == 1, 'even m has no m-point tight set; use odd m'
        T0 = list(range(1, m + 1))
    T = list(T0)
    Qcache = None
    for it in range(maxit):
        B = matrix_F(T, m)
        u = solve_frac(B, [Fraction(1)] * m)
        if u is None:
            return {'status': 'singular', 'T': T, 'it': it}
        Q = q_values(u, k)
        bad = [n for n in range(1, k + 1) if Q[n] < 1]
        if bad:
            return {'status': 'infeasible_basis', 'T': T, 'it': it, 'bad': bad[:5]}
        Bt = [[B[i][j] for i in range(m)] for j in range(m)]
        y = solve_frac(Bt, [Fraction(F[j]) for j in range(1, m + 1)])
        neg = [j for j in range(m) if y[j] < 0]
        if not neg:
            val = Fraction(1) - sum(u[j] * F[j + 1] for j in range(m))
            return {'status': 'optimal', 'T': T, 'it': it, 'u': u, 'y': y,
                    'Q': Q, 'Mstar': sum(u[j] * F[j + 1] for j in range(m)),
                    'value': val}
        # Bland's rule: smallest index with y<0 leaves; direction d = B^{-1} e_i
        i = min(neg)
        d = solve_frac(B, [Fraction(1) if j == i else Fraction(0) for j in range(m)])
        Tset = set(T)
        best = None
        for n in range(1, k + 1):
            if n in Tset:
                continue
            w = sum(d[j] * falling(n, j + 1) for j in range(m))
            if w < 0:
                ratio = (Q[n] - 1) / (-w)
                if best is None or ratio < best[0] or (ratio == best[0] and n < best[1]):
                    best = (ratio, n)
        if best is None:
            return {'status': 'unbounded', 'T': T, 'it': it}
        theta, nstar = best
        if theta == 0:                      # degenerate pivot: keep feasibility
            pass
        T[i] = nstar
    return {'status': 'maxit', 'T': T, 'it': maxit}


def dual_witness_from(T, F, m):
    """Exact y supported on T solving all m moment equations."""
    A = matrix_F(T, m)
    At = [[A[i][j] for i in range(m)] for j in range(m)]
    return solve_frac(At, [Fraction(F[j]) for j in range(1, m + 1)])


if __name__ == '__main__':
    import json, sys, time
    from fractions import Fraction
    mom = {(r['q'], r['t']): r for r in json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'moments_q128.json'))['rows']}
    from lpcore import check_primal, check_dual
    for q, t in [(25, 5), (67, 5), (128, 6), (128, 10), (127, 10), (16, 8)]:
        if (q, t) not in mom:
            continue
        rec = mom[(q, t)]
        F = [Fraction(s) for s in rec['factorial_moments']]
        k = rec['k']
        for m in (2 * t - 1,):
            t0 = time.time()
            r = exact_uLP(F, k, m)
            dt = time.time() - t0
            print('q=%d t=%d k=%d m=%d status=%s it=%d  Mstar=%s value=%s  %.2fs' % (
                q, t, k, m, r['status'], r['it'],
                str(r.get('Mstar')), str(r.get('value')), dt))
            if r['status'] == 'optimal':
                ok, val = check_primal(r['u'], F, k)
                print('    primal check', ok, val, '| dual y>=0:', all(v >= 0 for v in r['y']),
                      'mass', sum(r['y']))
