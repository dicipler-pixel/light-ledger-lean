#!/usr/bin/env python3
"""Standalone exact replay of certificates_1_100.json.

This intentionally imports none of the generator/search modules.  Floats are
used only to display already-proved comparisons, never to make a decision.
"""
import json
from fractions import Fraction as F
from math import factorial
import sys


def primal_value(t, roots):
    """Independent forward-difference evaluation from the polynomial values."""
    m = 2*t+1
    denominator = 1
    for a in roots:
        denominator *= a*(a+1)
    vec = []
    for n in range(m+1):
        h = 1-n
        for a in roots:
            h *= (n-a)*(n-a-1)
        vec.append(h)
    answer = F(0)
    for j in range(m+1):
        answer += F(vec[0]*t**j, factorial(j)*denominator)
        vec = [vec[i+1]-vec[i] for i in range(len(vec)-1)]
    return answer


def fall(n,j):
    z = 1
    for i in range(j):
        z *= n-i
    return z


def exp_interval(t, J=None):
    """Rigorous L <= e^t <= U in Fraction, from the Taylor tail at J>t."""
    J = J or 12*t+80
    assert J > t
    term = F(1)
    L = F(1)
    for j in range(1,J):
        term *= F(t,j)
        L += term
    tail_term = term*F(t,J)
    tail_bound = tail_term*F(J+1,J+1-t)
    return L, L+tail_bound


def main(path):
    ledger = json.load(open(path))
    rows = ledger['rows']
    assert [r['t'] for r in rows] == list(range(1,101))
    eff = {}
    for r in rows:
        t = r['t']; m = 2*t+1; roots = r['roots']
        assert len(roots) == t and r['m'] == m
        assert all(isinstance(a,int) and a >= 2 for a in roots)
        assert all(roots[i]+2 <= roots[i+1] for i in range(t-1))
        nodes = [1] + sorted(a+k for a in roots for k in (0,1))
        assert len(nodes) == m and len(set(nodes)) == m
        masses = [(n,F(y)) for n,y in r['dual_masses']]
        assert [n for n,y in masses] == nodes
        assert all(y >= 0 for n,y in masses)
        if t >= 3:
            assert all(y > 0 for n,y in masses), (t,'degenerate dual')
        # Every factorial moment, independently replayed from the ledger.
        for j in range(1,m+1):
            got = sum((y*fall(n,j) for n,y in masses), F(0))
            assert got == t**j, (t,j,got,t**j)
        value = F(r['value'])
        assert 1-sum((y for n,y in masses),F(0)) == value
        assert primal_value(t,roots) == value
        assert 0 < value < 1
        eff[t] = value
    print('PASS: all 100 rows: exact nonnegative masses, all 10100 factorial-moment equations, mass sums, root forms and independently recomputed primal values')
    print('PASS: every row t>=3 has strictly positive masses at zero and all positive root nodes, so the fixed-support hypergeometric perturbation theorem applies')
    print('PASS: P(0)=1 by normalization; P(n)<=0 for every positive integer n follows from (n-a)(n-a-1)>=0 and 1-n<=0 (no finite tail truncation)')
    checks = [(20,F(3,5)),(38,F(1,2)),(39,F(1,2)),(100,F(43,100))]
    bounds = {}
    for t,_ in checks + [(9,None),(10,None),(39,None),(40,None)]:
        if t not in bounds:
            bounds[t] = exp_interval(t)
    for t,c in checks:
        L,U = bounds[t]
        assert eff[t]*U < c, (t,c,float(eff[t]*U))
        print(f'RIGOROUS: t={t}, eff < {c}; bracket=({float(eff[t]*L):.12f},{float(eff[t]*U):.12f})')
    for a,b in [(9,10),(39,40)]:
        assert eff[a]*bounds[a][1] < eff[b]*bounds[b][0]
        print(f'RIGOROUS rebound: eff({a}) < eff({b}); brackets='
              f'({float(eff[a]*bounds[a][0]):.12f},{float(eff[a]*bounds[a][1]):.12f}) and '
              f'({float(eff[b]*bounds[b][0]):.12f},{float(eff[b]*bounds[b][1]):.12f})')
    print('ALL EXACT REPLAY AND RATIONAL EXPONENTIAL-BOUND CHECKS PASSED')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv)>1 else 'certificates_1_100.json')
