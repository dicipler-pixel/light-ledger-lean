#!/usr/bin/env python3
"""Two-moment control of the good-multiplier fraction F = Pr(W_r > 0).  Exact.

Claim 1 (lower bound).  For any random W with 0 <= W <= k, mean lam > 0,
second moment mu2:            F = 1 - P(W=0) >= lam^2/mu2 = lam^2/(lam^2+Var W).
  Proof: lam = sum_{w>=1} w p_w = sum (w sqrt(p_w)) sqrt(p_w) and Cauchy-Schwarz
  gives lam^2 <= (sum w^2 p_w)(sum_{w>=1} p_w) = mu2 * F.  [Paley-Zygmund]

Claim 2 (sharpness).  If mu2/lam <= k the law P(W=0)=1-lam^2/mu2,
  P(W=mu2/lam)=lam^2/mu2 has the same (lam,mu2) and F = lam^2/mu2, so no
  function of (lam,mu2,k) can give a larger bound.  Equivalently the maximum of
  p_0 over the moment-matching polytope is 1-lam^2/mu2, which is what the exact
  vertex scan below checks (vertices have <=3 atoms; only supports containing 0
  matter for a positive p_0).

Everything is fractions.Fraction; no code is imported from m1 or m4.
"""
import json
from fractions import Fraction as Fr

SRC = '/workspace/nucleus/work/projects/p-53201fa78a4546d781a31ed3f7a486be/repo/results/erdos30/L2_instrument/stein/stein_gaps_results.json'


def max_p0(k, lam, mu2):
    """max p_0 over laws on {0..k} with mean lam and second moment mu2."""
    best = None
    # supports {0,a}
    for a in range(1, k + 1):
        if a * a == 0:
            continue
        # p_a*a = lam, p_a*a^2 = mu2  => a = mu2/lam
        if a * lam == mu2 and a * a == mu2 * (a / a):  # degenerate guard
            pass
    # 2-atom {0,a}: a = mu2/lam
    if lam != 0:
        a = mu2 / lam
        if a <= k:
            p0 = 1 - lam / a
            if 0 <= p0 <= 1:
                best = p0
    # 3-atom {0,a,b}
    for a in range(1, k + 1):
        for b in range(a + 1, k + 1):
            na = b * lam - mu2
            nb = mu2 - a * lam
            if na < 0 or nb < 0:
                continue
            pa = na / (a * (b - a))
            pb = nb / (b * (b - a))
            p0 = 1 - pa - pb
            if 0 <= p0 <= 1 and (best is None or p0 > best):
                best = p0
    return best


def main():
    rows = json.load(open(SRC))['rows']
    out = []
    checked = 0
    sharp_ok = 0
    for row in rows:
        lam = Fr(row['lambda'])
        if lam == 0:
            continue
        k = row['k']; var = Fr(row['Var_W']); mu2 = var + lam * lam
        F = Fr(row['P_W_positive'])
        B = None if row['B_star'] is None else Fr(row['B_star'])
        cs = lam * lam / mu2                          # Claim 1
        assert cs <= F, ('CS violated!', row['q'], row['r'])
        steinQ = (lam / (1 + lam)) * max(Fr(0), 1 - B)  # exact rational Stein bound
        assert steinQ <= F
        m = max_p0(k, lam, mu2)
        # every law in the class has F >= cs and the 2-atom law attains cs, so
        # max p_0 must be exactly 1-cs whenever that 2-atom law is feasible.
        if m is not None and mu2 / lam <= k:
            checked += 1
            assert 1 - m == cs, ('sharpness failed', row['q'], row['r'], 1 - m, cs)
            sharp_ok += 1
        out.append(dict(q=row['q'], k=k, r=row['r'], lam=str(lam), var=str(var),
                        lam_f=float(lam), var_f=float(var), F=str(F), F_f=float(F),
                        cs=str(cs), cs_f=float(cs), steinf=float(steinQ),
                        var_over_lam=float(var / lam)))
    json.dump(out, open('two_moment_rows.json', 'w'), indent=1)
    n = len(out)
    print('live rows            ', n)
    print('CS <= F verified on  ', n, 'rows (assertion)')
    print('exact sharpness (max p_0 = 1-CS) verified on', sharp_ok, 'of', checked, 'rows with mu2/lam<=k')
    print('mean bound: CS %.4f  Stein %.4f   mean F %.4f' % (
        sum(x['cs_f'] for x in out) / n, sum(x['steinf'] for x in out) / n,
        sum(x['F_f'] for x in out) / n))
    print('min/max CS   %.4f / %.4f' % (min(x['cs_f'] for x in out), max(x['cs_f'] for x in out)))
    print('rows with CS >= 0.9:', sum(1 for x in out if x['cs_f'] >= 0.9),
          '   rows with Stein >= 0.9:', sum(1 for x in out if x['steinf'] >= 0.9))
    print('rows where CS == F exactly:', sum(1 for x in out if Fr(x['cs']) == Fr(x['F'])))
    print('Var/lam range %.3f .. %.3f' % (min(x['var_over_lam'] for x in out),
                                          max(x['var_over_lam'] for x in out)))
    print('CS bound at c=0.5 thresholds (r=round(k log k/2)):')
    for x in out:
        if abs(x['r'] - round(0.5 * x['k'] * __import__('math').log(x['k']))) <= 0:
            print('   q=%3d k=%3d r=%4d  lam=%.3f  Cs=%.4f  F=%.4f' % (x['q'], x['k'], x['r'], x['lam_f'], x['cs_f'], x['F_f']))


if __name__ == '__main__':
    main()
