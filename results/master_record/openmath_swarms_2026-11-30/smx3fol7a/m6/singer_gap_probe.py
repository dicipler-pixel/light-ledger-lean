#!/usr/bin/env python3
"""Exact Singer difference-set and best-unit gap probe for prime q.

All field operations, differences, gaps and ratios use integers/Fraction.
The maximum over units M(q) is deliberately not reported: this script probes
only the minimum, relevant to a possible asymptotic extremal sequence.
"""
from fractions import Fraction
from math import gcd
from sympy import factorint


def trim(a, p):
    while len(a) > 1 and a[-1] % p == 0:
        a.pop()
    for i in range(len(a)):
        a[i] %= p
    return a


def mul(a, b, p, monic):
    z = [0] * 5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            z[i+j] = (z[i+j] + x*y) % p
    # x^3 = -monic[0]-monic[1]*x-monic[2]*x^2.
    for e in range(4, 2, -1):
        t = z[e] % p
        if t:
            z[e] = 0
            z[e-3] = (z[e-3] - t*monic[0]) % p
            z[e-2] = (z[e-2] - t*monic[1]) % p
            z[e-1] = (z[e-1] - t*monic[2]) % p
    return [t % p for t in z[:3]]


def powx(e, p, monic):
    a = [1, 0, 0]
    b = [0, 1, 0]
    while e:
        if e & 1:
            a = mul(a, b, p, monic)
        b = mul(b, b, p, monic)
        e //= 2
    return a


def primitive_cubic(p):
    N = p**3-1
    primes = list(factorint(N))
    for c in range(1, p):
        for b in range(p):
            for a in range(p):
                monic = [c, b, a]
                if any((x**3+a*x*x+b*x+c) % p == 0 for x in range(p)):
                    continue
                if all(powx(N//ell, p, monic) != [1, 0, 0] for ell in primes):
                    return monic


def singer_prime(p):
    monic = primitive_cubic(p)
    c, b, a = monic
    v = p*p+p+1
    tx, tx2 = -a % p, (a*a-2*b) % p
    x = [0, 1, 0]
    D = []
    for i in range(v):
        tr = (3*x[0] + tx*x[1] + tx2*x[2]) % p
        if tr == 0:
            D.append(i)
        x = mul(x, [0, 1, 0], p, monic)
    assert len(D) == p+1, (p, len(D), monic)
    diffs = [0]*v
    for x in D:
        for y in D:
            if x != y:
                diffs[(x-y) % v] += 1
    assert diffs[1:] == [1]*(v-1)
    return v, D, monic


def gaps(P, d):
    Q = sorted(set(P))
    return [Q[(i+1) % len(Q)]-Q[i] if i+1 < len(Q) else Q[0]+d-Q[i]
            for i in range(len(Q))]


def probe(p, n=1):
    v, D, monic = singer_prime(p)
    assert v % n == 0
    d = v//n
    P = sorted(set(x % d for x in D))
    s = len(P)
    best = None
    best_u = None
    for u in range(1, d):
        if gcd(u, d) != 1:
            continue
        G = max(gaps([(u*x) % d for x in P], d))
        if best is None or G < best:
            best, best_u = G, u
    ratio = Fraction(best*s, d)
    flat = Fraction(n*d, s*s)
    return dict(p=p, n=n, d=d, s=s, min_G=best, unit=best_u,
                normalized=ratio, nd_over_s2=flat, monic=monic)


if __name__ == '__main__':
    import sys
    for p in map(int, sys.argv[1:] or [2, 3, 5, 7, 11, 13, 17, 19]):
        n = 3 if p % 3 == 1 else 1
        ans = probe(p, n)
        print('q=%(p)d n=%(n)d d=%(d)d s=%(s)d minG=%(min_G)d '
              'u=%(unit)d G/mu=%(normalized)s=%(approx).12f '
              'nd/s^2=%(nd_over_s2)s poly=%(monic)s' %
              dict(ans, approx=float(ans['normalized'])))
