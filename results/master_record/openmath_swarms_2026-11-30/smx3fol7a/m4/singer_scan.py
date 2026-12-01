#!/usr/bin/env python3
"""Exact Singer difference sets for prime q, using GF(q^3).
D={i mod q^2+q+1 : Tr(beta^i)=0} for a primitive beta in GF(q^3)^*.
The checker verifies the planar perfect-difference property directly.
"""
import argparse, math, json
from fractions import Fraction
from sympy import factorint, primerange

class Field:
    def __init__(self, p, A, B, C):
        self.p, self.A, self.B, self.C = p, A % p, B % p, C % p
        self.N = p**3 - 1
        self.factors = factorint(self.N)
    def mul(self, x, y):
        p = self.p
        a, b, c = x; d, e, f = y
        t3, t4 = (b*f + c*e) % p, (c*f) % p
        con = (a*d - self.C*t3 + self.A*self.C*t4) % p
        mid = (a*e + b*d - self.B*t3 + (self.A*self.B-self.C)*t4) % p
        top = (a*f + b*e + c*d - self.A*t3 + (self.A*self.A-self.B)*t4) % p
        return con, mid, top
    def one(self): return (1, 0, 0)
    def pow(self, x, n):
        z = self.one()
        while n:
            if n & 1: z = self.mul(z, x)
            x = self.mul(x, x); n >>= 1
        return z
    def frob(self, x): return self.pow(x, self.p)
    def trace(self, x):
        y = self.frob(x); z = self.frob(y)
        return tuple((x[i]+y[i]+z[i]) % self.p for i in range(3))
    def primitive(self):
        for c in range(self.N):
            x = (c % self.p, (c//self.p) % self.p, c//(self.p*self.p))
            if x == (0, 0, 0): continue
            if all(self.pow(x, self.N//ell) != self.one() for ell in self.factors):
                return x
        raise RuntimeError('no primitive element')

def find_irreducible_field(p):
    for A in range(p):
        for B in range(p):
            for C in range(1, p):
                if all((x**3 + A*x*x + B*x + C) % p for x in range(p)):
                    return Field(p, A, B, C)
    raise RuntimeError('no irreducible cubic')

def singer_prime(p):
    F = find_irreducible_field(p); beta = F.primitive()
    v = p*p+p+1; D = []; x = F.one()
    for i in range(F.N):
        tr = F.trace(x)
        assert tr[1:] == (0,0)
        if tr[0] == 0:
            j = i % v
            if j not in D: D.append(j)
        x = F.mul(x, beta)
    assert x == F.one(); D.sort()
    assert len(D) == p+1, (p, len(D), D, beta)
    check_planar(v, D)
    return F, beta, D

def check_planar(v, D):
    counts = [0]*v
    for a in D:
        for b in D:
            if a != b: counts[(a-b) % v] += 1
    assert counts[0] == 0
    assert all(x == 1 for x in counts[1:]), (v, D, counts)

def gap(P, modulus):
    Q = sorted(P)
    return max([Q[i+1]-Q[i] for i in range(len(Q)-1)] + [Q[0]+modulus-Q[-1]])

def scan(p):
    F, beta, D = singer_prime(p); v = p*p+p+1
    units = [u for u in range(1, v) if math.gcd(u, v) == 1]
    best = None; worst = None; rows = []
    for u in units:
        g = gap([(u*a) % v for a in D], v)
        rows.append((u,g))
        if best is None or g < best[1]: best = (u,g)
        if worst is None or g > worst[1]: worst = (u,g)
    mu = Fraction(v, p+1)
    def out(row):
        u,g=row
        return {'u':u,'G_adjacent':g,'G_empty':g-1,
                'ratio_adjacent':str(Fraction(g,1)/mu),
                'ratio_empty':str(Fraction(g-1,1)/mu)}
    return {'q':p,'v':v,'k':p+1,'poly_t3_plus':[F.A,F.B,F.C],
            'primitive':beta,'D':D,'phi':len(units),
            'min_unit':out(best),'max_unit':out(worst),
            'identity':out((1,gap(D,v))), 'all_unit_gaps':rows}

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('q', type=int, nargs='+'); ap.add_argument('--output')
    args = ap.parse_args(); ans = []
    for p in args.q:
        assert list(primerange(p,p+1)) == [p], 'expect prime q'
        r = scan(p); ans.append(r)
        print(json.dumps({k:v for k,v in r.items() if k not in ('all_unit_gaps','D')}, sort_keys=True), flush=True)
    if args.output:
        with open(args.output,'w') as f: json.dump(ans,f,indent=2)
