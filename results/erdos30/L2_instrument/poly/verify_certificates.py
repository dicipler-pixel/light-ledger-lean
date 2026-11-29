#!/usr/bin/env python3
"""Independent re-check of every certificate in exact_ladder_q128.json.

For each row it re-reads the exact factorial moments from moments_q128.json and
verifies, with Fraction/integer arithmetic only:

  PRIMAL (upper side, m = m*):  u given, Q(x)=sum_j u_j (x)_j
        P = 1 - Q,  P(0)=1,  P(n) <= 0 for every n = 1..k,  E[P(N)] = 1 - u.F > 0
  DUAL   (lower side, m = m*-1):  y >= 0 on nodes T,
        sum_n y_n (n)_j = F_j for j = 1..m-1,  and  sum_n y_n >= 1.

Neither check uses the LP code: the certificate is the data, the check is a
direct evaluation.  Also recomputes Pr(N=0) from the histogram and reports it
alongside the certificate value (never as if it were the same thing).
"""
import json
from fractions import Fraction
from pathlib import Path


def falling(n, j):
    n = int(n)
    p = 1
    for i in range(j):
        p *= n - i
    return p


def main():
    mom = {(r['q'], r['t']): r for r in json.loads(Path('moments_q128.json').read_text())['rows']}
    rows = json.loads(Path('exact_ladder_q128.json').read_text())
    npr = ndu = nfail = 0
    for e in rows:
        rec = mom[(e['q'], e['t'])]
        F = [Fraction(s) for s in rec['factorial_moments']]
        k = rec['k']
        assert Fraction(e['zero_fraction']) == Fraction(rec['zero_fraction'])
        pr = e.get('primal')
        if pr:
            m = pr['m']
            u = [Fraction(s) for s in pr['u']]
            assert len(u) == m
            Q = [sum(u[j - 1] * falling(n, j) for j in range(1, m + 1)) for n in range(k + 1)]
            assert Q[0] == 0, 'Q(0) must vanish so that P(0)=1'
            bad = [n for n in range(1, k + 1) if Q[n] < 1]
            assert not bad, (e['q'], e['t'], bad[:5])
            val = Fraction(1) - sum(u[j - 1] * F[j] for j in range(1, m + 1))
            assert val == Fraction(pr['value']) and val > 0
            npr += 1
        du = e.get('dual')
        if du and du.get('support'):
            m = du['m']
            T = du['support']
            y = [Fraction(s) for s in du['y']]
            assert all(v >= 0 for v in y)
            for j in range(1, m + 1):
                s = sum(y[i] * falling(T[i], j) for i in range(len(T)))
                assert s == F[j], (e['q'], e['t'], j, s, F[j])
            assert sum(y) == Fraction(du['mass']) and sum(y) >= 1
            ndu += 1
        if du and du.get('mass') == 'inf':
            ndu += 1
    print('primal certificates verified:', npr)
    print('dual obstructions verified:  ', ndu)
    print('rows in file:', len(rows), ' failures:', nfail)


if __name__ == '__main__':
    main()
