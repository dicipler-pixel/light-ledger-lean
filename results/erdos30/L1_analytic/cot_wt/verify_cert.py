"""Independent exact checker for a WT-triple certificate (Carter-O'Bryant-Tao framework).

Usage:  python3 verify_cert.py cert_400.json
        python3 verify_cert.py --cot            # replay COT's own asymptotic witness

All arithmetic is exact (fractions.Fraction). No floating point in any decision.

Definitions checked (COT, Definition 2.1 'WT-triple'):
  (i)   t(x) = 1 for x in (0, sigma-upsilon)
  (ii)  int w = 1
  (iii) E||t||_2^2 <= sigma + alpha      (alpha is computed from the data)
  (iv)  E||w||_2^2 <= beta              (beta computed)
  (v)   E[w * w~ (x)] >= 0 for all x    (checked as w >= 0 pointwise: 'strong' form)
  (vi)  E[w * t (x)] >= 1 for all x in (0, sigma)
Data convention: delta = upsilon/N, w_i = sum_j G[i][j]/G_den * 1_[j d,(j+1)d),
H is the mirrored table array, t = 1 on the middle block H[i][N:2N].
E[w*t](j delta) = delta * sum_i p_i * sum_{m<N} G[i][m] H[i][j+m].
The convolutions are piecewise linear in x with breakpoints only at multiples of delta,
so checking x = j*delta for j = 0..2N checks the whole interval (0, sigma).
"""
import json
import sys
from fractions import Fraction as F


def check(cert, verbose=True):
    ups = F(*cert['upsilon'])
    sigma = 2 * ups
    N = cert['N']
    K = cert['K']
    d = ups / N
    Gd = F(cert['G_den'])
    Hd = F(cert['H_den'])
    Pd = F(cert['p_den'])
    G = [[F(v) / Gd for v in row] for row in cert['G']]
    H = [[F(v) / Hd for v in row] for row in cert['H']]
    p = [F(v) / Pd for v in cert['p']]
    ok = True

    def chk(cond, msg):
        nonlocal ok
        ok = ok and bool(cond)
        if verbose:
            print(('PASS  ' if cond else 'FAIL  ') + msg)

    chk(len(G) == K and all(len(r) == N for r in G), 'G is K x N = %d x %d' % (K, N))
    chk(len(H) == K and all(len(r) == 3 * N for r in H), 'H is K x 3N = %d x %d' % (K, 3 * N))
    chk(all(x == 1 for i in range(K) for x in H[i][N:2 * N]),
        '(i) t(x) = 1 on the flat middle block (0, sigma-upsilon)')
    sums = [sum(G[i]) * d for i in range(K)]
    chk(all(s == 1 for s in sums), '(ii) int w_i = 1 for every atom (exact): %s' % set(sums))
    chk(all(x >= 0 for r in G for x in r), '(v) w_i >= 0 pointwise (hence E[w*w~] >= 0 everywhere)')
    chk(all(x >= 0 for r in H for x in r), '(strong) t_i >= 0 pointwise')
    chk(sum(p) == 1 and all(x >= 0 for x in p), 'p >= 0, sum p = 1 (exact)')

    vals = []
    for j in range(2 * N + 1):
        s = F(0)
        for i in range(K):
            s += p[i] * sum(G[i][m] * H[i][j + m] for m in range(N))
        vals.append(s * d)
    m = min(vals)
    jm = vals.index(m)
    chk(m >= 1, '(vi) E[w*t](x) >= 1 on (0,sigma): min over the %d grid points = %s (j=%d), float %.17g'
        % (2 * N + 1, m, jm, float(m)))
    chk(max(vals) > m, 'nondegenerate: max conv = %.17g' % float(max(vals)))

    alpha = d * sum(p[i] * sum(x * x for x in H[i]) for i in range(K)) - sigma
    beta = d * sum(p[i] * sum(x * x for x in G[i]) for i in range(K))
    chk(alpha > 0 and beta > 0, '(iii)/(iv) alpha = %.17g, beta = %.17g, both > 0' % (float(alpha), float(beta)))
    four = 4 * alpha * beta
    thr = F(188607, 100000) ** 2
    chk(four < thr, '4*alpha*beta = %.17g < 1.88607^2 = %.17g   ==>  2 sqrt(alpha beta) < 1.88607'
        % (float(four), float(thr)))
    import math
    b = 2 * math.sqrt(float(alpha) * float(beta))
    if verbose:
        print('INFO  b = 2 sqrt(alpha beta) = %.12f   (exactly certified: b^2 = 4 alpha beta = %s)'
              % (b, four))
    # k0 = 4 (1 + ups sqrt(beta/alpha))^2 <= 483  <=>  sqrt(x2) <= R  <=>  4 x2 <= R^2, x2 = ups^2 beta/alpha
    x2 = ups * ups * beta / alpha
    R = F(483, 4) - 1 - x2
    k0ok = (R >= 0) and (4 * x2 <= R * R)
    chk(k0ok, 'k_0 = 4(1+ups sqrt(beta/alpha))^2 <= 483 exactly (float %.6f)'
        % (4 * (1 + math.sqrt(float(x2))) ** 2))
    if verbose:
        print('INFO  alpha = %s' % alpha)
        print('INFO  beta  = %s' % beta)
    return ok, alpha, beta


if __name__ == '__main__':
    if sys.argv[1] == '--cot':
        import subprocess
        print('Replaying Carter-O\'Bryant-Tao, Table 1 (upsilon,alpha,beta)=(10,0.944814,0.941259):')
        d = 'sidonerr/asymptotic'
        cert = {'upsilon': [10, 1], 'N': None, 'K': 6}
        from fractions import Fraction
        def rm(f):
            return [[Fraction(x) for x in line.strip().split(',')] for line in open(f)]
        G = rm(d + '/G.txt'); H = rm(d + '/H.txt'); p = rm(d + '/p.txt')[0]
        N = len(G[0])
        ds = {N}
        cert = {'upsilon': [10, 1], 'N': N, 'K': len(G),
                'G_den': 1, 'G': [[str(x) for x in r] for r in G],
                'H_den': 1, 'H': [[str(x) for x in r] for r in H],
                'p_den': 1, 'p': [str(x) for x in p]}
        # json round trip needs plain types; build directly instead
        ups = Fraction(10); sig = 20; dlt = ups / N
        Gf = G; Hf = H; pf = p
        vals = []
        for j in range(2 * N + 1):
            s = sum(pf[i] * sum(Gf[i][mm] * Hf[i][j + mm] for mm in range(N)) for i in range(len(G)))
            vals.append(s * dlt)
        mm_ = min(vals)
        Hf = [[x / mm_ for x in r] for r in Hf]
        alpha = dlt * sum(pf[i] * sum(x * x for x in Hf[i]) for i in range(len(G))) - sig
        beta = dlt * sum(pf[i] * sum(x * x for x in Gf[i]) for i in range(len(G)))
        import math
        print('  covering conditions:', 2 * N + 1, ' inequalities; min cover/target =',
              float(mm_), '(exact', mm_, ')')
        print('  alpha =', alpha, '\n  beta  =', beta)
        print('  2 sqrt(alpha beta) = %.12f' % (2 * math.sqrt(float(alpha) * float(beta))))
        print('  k_0 = %.6f' % (4 * (1 + 10 * math.sqrt(float(beta / alpha))) ** 2))
        sys.exit(0)
    cert = json.load(open(sys.argv[1]))
    ok, a, b_ = check(cert)
    print('\nOVERALL:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)
