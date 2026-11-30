#!/usr/bin/env python3
"""Exact, dependency-free checks of selected Singer-gap review claims.
All finite-field operations are integer polynomial arithmetic; no floats.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def trim(a, p):
    a = [x % p for x in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def pdivmod(a, b, p):
    a, b = trim(a[:], p), trim(b[:], p)
    q = [0] * max(1, len(a)-len(b)+1)
    ib = pow(b[-1], -1, p)
    while len(a) >= len(b) and a != [0]:
        j = len(a)-len(b)
        c = a[-1]*ib % p
        q[j] = c
        for i, x in enumerate(b):
            a[i+j] = (a[i+j]-c*x) % p
        a = trim(a, p)
    return trim(q, p), a


def pmulmod(a, b, f, p):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = (c[i+j]+x*y) % p
    return pdivmod(c, f, p)[1]


def ppowmod(a, e, f, p):
    z = [1]
    while e:
        if e & 1:
            z = pmulmod(z, a, f, p)
        a = pmulmod(a, a, f, p)
        e //= 2
    return z


def pgcd(a, b, p):
    while b != [0]:
        a, b = b, pdivmod(a, b, p)[1]
    inv = pow(a[-1], -1, p)
    return trim([inv*x % p for x in a], p)


def is_irreducible_prime_poly(f, p):
    """Rabin's criterion in exact coefficient arithmetic."""
    m = len(f)-1
    assert f[-1] == 1 and m >= 1
    x = [0, 1]
    xmod = pdivmod(x, f, p)[1]
    if ppowmod(x, p**m, f, p) != xmod:
        return False
    mm, primes, ell = m, set(), 2
    while ell*ell <= mm:
        while mm % ell == 0:
            primes.add(ell)
            mm //= ell
        ell += 1
    if mm > 1:
        primes.add(mm)
    for ell in primes:
        h = ppowmod(x, p**(m//ell), f, p)
        delta = trim([(h[i] if i < len(h) else 0) - (x[i] if i < len(x) else 0)
                      for i in range(max(len(h), len(x)))], p)
        if pgcd(f, delta, p) != [1]:
            return False
    return True


def first_irreducible(p, m):
    tail = list(product(range(p), repeat=m))
    tail.sort(key=lambda c: (c[0] == 0, c))
    for c in tail:
        if c[0]:
            f = list(c)+[1]
            if is_irreducible_prime_poly(f, p):
                return f
    raise AssertionError


class PrimePowerField:
    """GF(p^m), encoded by base-p coefficient digits, low degree first."""
    def __init__(self, p, m, modulus=None):
        self.p, self.m, self.q = p, m, p**m
        self.mod = first_irreducible(p, m) if modulus is None else modulus
        assert len(self.mod) == m+1 and self.mod[-1] == 1
        assert is_irreducible_prime_poly(self.mod, p)
        self.zero, self.one = 0, 1 % p

    def digits(self, a):
        out = []
        for _ in range(self.m):
            out.append(a % self.p)
            a //= self.p
        assert a == 0
        return out

    def encode(self, ds):
        a, place = 0, 1
        for x in ds:
            a += x*place
            place *= self.p
        return a

    def add(self, a, b):
        return self.encode([(x+y) % self.p for x, y in zip(self.digits(a), self.digits(b))])

    def neg(self, a):
        return self.encode([(-x) % self.p for x in self.digits(a)])

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        aa, bb = self.digits(a), self.digits(b)
        c = [0]*(2*self.m-1)
        for i, x in enumerate(aa):
            for j, y in enumerate(bb):
                c[i+j] = (c[i+j]+x*y) % self.p
        for j in range(2*self.m-2, self.m-1, -1):
            x = c[j] % self.p
            for i in range(self.m):
                c[j-self.m+i] = (c[j-self.m+i]-x*self.mod[i]) % self.p
        return self.encode(c[:self.m])

    def power(self, a, e):
        z = self.one
        while e:
            if e & 1:
                z = self.mul(z, a)
            a = self.mul(a, a)
            e //= 2
        return z

    def inv(self, a):
        assert a != 0
        return self.power(a, self.q-2)

    def scalar(self, n):
        return self.encode([n % self.p]+[0]*(self.m-1))


class CubicField:
    """GF(base^3), encoded a+b*y+c*y^2 for a monic cubic in y."""
    def __init__(self, base, mod):
        self.F, self.mod = base, mod
        self.q = base.q**3
        self.zero, self.one, self.y = 0, 1, base.q

    def parts(self, a):
        q = self.F.q
        return a % q, (a//q) % q, a//(q*q)

    def encode(self, z):
        q = self.F.q
        return z[0]+q*z[1]+q*q*z[2]

    def add(self, a, b):
        return self.encode([self.F.add(x, y) for x, y in zip(self.parts(a), self.parts(b))])

    def neg(self, a):
        return self.encode([self.F.neg(x) for x in self.parts(a)])

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        F = self.F
        aa, bb = self.parts(a), self.parts(b)
        c = [F.zero]*5
        for i in range(3):
            for j in range(3):
                c[i+j] = F.add(c[i+j], F.mul(aa[i], bb[j]))
        for j in (4, 3):
            x = c[j]
            for i in range(3):
                c[j-3+i] = F.sub(c[j-3+i], F.mul(x, self.mod[i]))
        return self.encode(c[:3])

    def power(self, a, e):
        z = self.one
        while e:
            if e & 1:
                z = self.mul(z, a)
            a = self.mul(a, a)
            e //= 2
        return z

    def no_cubic_root(self):
        for a in range(self.F.q):
            val = self.F.zero
            for coeff in reversed(self.mod+[self.F.one]):
                val = self.F.add(self.F.mul(val, a), coeff)
            if val == 0:
                return False
        return True

    def primitive_y(self):
        N = self.q-1
        fac, nn, ell = [], N, 2
        while ell*ell <= nn:
            if nn % ell == 0:
                fac.append(ell)
                while nn % ell == 0:
                    nn //= ell
            ell += 1
        if nn > 1:
            fac.append(nn)
        return self.power(self.y, N) == self.one and all(
            self.power(self.y, N//r) != self.one for r in fac)


def primitive_cubic_field(F):
    q = F.q
    # Certified shortcut for the one larger case; the fallback remains exhaustive.
    preferred = {(3,5): [4,0,3]}
    if (F.p,F.m) in preferred:
        E = CubicField(F, preferred[(F.p,F.m)])
        assert E.no_cubic_root() and E.primitive_y()
        return E
    for c0 in range(1, q):
        for c1 in range(q):
            for c2 in range(q):
                E = CubicField(F, [c0, c1, c2])
                if E.no_cubic_root() and E.primitive_y():
                    return E
    raise AssertionError


def make_singer(q, p, m):
    F = PrimePowerField(p, m)
    E = primitive_cubic_field(F)
    v = q*q+q+1
    c0, c1, c2 = E.mod
    # Tr(1)=3, Tr(y)=-c2, Tr(y^2)=c2^2-2*c1.
    t1, ty = F.scalar(3), F.neg(c2)
    ty2 = F.sub(F.mul(c2, c2), F.mul(F.scalar(2), c1))
    D, z = [], E.one
    for i in range(v):
        a, b, c = E.parts(z)
        tr = F.add(F.add(F.mul(a, t1), F.mul(b, ty)), F.mul(c, ty2))
        if tr == F.zero:
            D.append(i)
        # Multiply by y using y^3=-c0-c1*y-c2*y^2 (sparse, exact).
        cc0, cc1, cc2 = F.mul(c,c0), F.mul(c,c1), F.mul(c,c2)
        z = E.encode([F.neg(cc0), F.sub(a,cc1), F.sub(b,cc2)])
    assert len(D) == q+1 and len(set(D)) == q+1
    # Full planar-difference-set certificate: k(k-1)=v-1 exactly once each.
    diffs = Counter((a-b) % v for a in D for b in D if a != b)
    assert len(diffs) == v-1 and set(diffs.values()) == {1} and 0 not in diffs
    return D, F.mod, E.mod


def stabiliser(P, d):
    S = set(P)
    return sorted(u for u in range(1, d) if gcd(u, d) == 1
                  and {(u*x) % d for x in P} == S)


def multiplicative_order(a, d):
    if gcd(a, d) != 1:
        return None
    z, r = 1, 0
    while True:
        z = z*a % d
        r += 1
        if z == 1:
            return r


def mobius(n):
    ans, p, m = 1, 2, n
    while p*p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            ans = -ans
        p += 1
    if m > 1:
        ans = -ans
    return ans


def totient(n):
    return sum(gcd(a, n) == 1 for a in range(1, n+1))


def ramanujan(d, t):
    return sum(e*mobius(d//e) for e in range(1, d+1) if d % e == 0 and t % e == 0)


def ramanujan_closed(d, t):
    g, m = gcd(d, t), d//gcd(d, t)
    return mobius(m)*(totient(d)//totient(m))


def check_ramanujan():
    assert ramanujan(91, 13) == ramanujan_closed(91, 13) == -12
    for d in range(1, 151):
        for t in range(d):
            c = ramanujan(d, t)
            assert c == ramanujan_closed(d, t)
            assert abs(c) <= gcd(d, t)
    print('Ramanujan: c_91(13)=-12; closed formula and gcd bound checked d<=150.')


def unit_cover_count(P, d, t):
    return sum(gcd(u, d) == 1 and any((u*p) % d == t for p in P) for u in range(d))


def strata_count(P, d, t):
    g, dp = gcd(t, d), d//gcd(t, d)
    if t == 0:
        return totient(d) if 0 in P else 0
    pg = sum(gcd(p, d) == g for p in P)
    return totient(d)//totient(dp)*pg


def check_unit_cover():
    # Every subset P and every t, not random sampling.
    for d in range(2, 13):
        for mask in range(1 << d):
            P = [p for p in range(d) if mask >> p & 1]
            for t in range(d):
                assert unit_cover_count(P, d, t) == strata_count(P, d, t)
    print('Unit-cover gcd strata: exhaustive for every P subset Z/d, 2<=d<=12.')


def autocorrelation(w, t):
    d = len(w)
    return sum(w[x]*w[(x+t) % d] for x in range(d))


def support_second_moment(P, d, u):
    A = {(u*x) % d for x in P}
    N = [int(a in A)+int((a+1) % d in A) for a in range(d)]
    return sum(x*x for x in N)


def check_support_vs_multiset(D, d, n, f, P):
    q = len(D)-1
    k = q+1
    assert autocorrelation(f, 0) == k+n-1
    assert all(autocorrelation(f, t) == n for t in range(1, d))
    ind = [int(x in P) for x in range(d)]
    # The support autocorrelation is not constant on nonzero lags.
    assert len({autocorrelation(ind, t) for t in range(1, d)}) > 1
    # Coverage moments, directly checked for every unit and r <= 5.
    for u in range(1, d):
        if gcd(u, d) != 1:
            continue
        A = {(u*x) % d for x in P}
        fu = [f[(pow(u, -1, d)*x) % d] for x in range(d)]
        indA = [int(x in A) for x in range(d)]
        for r in range(1, min(5, d-1)+1):
            C = [sum(fu[(a+j) % d] for j in range(r)) for a in range(d)]
            assert sum(C) == r*k
            assert sum(x*x for x in C) == r*(q+n*r)
            Cs = [sum(indA[(a+j) % d] for j in range(r)) for a in range(d)]
            expected = r*len(P)+2*sum((r-h)*autocorrelation(indA, h)
                                        for h in range(1, r))
            assert sum(Cs) == r*len(P) and sum(x*x for x in Cs) == expected


def cyclic_gap(P, d):
    P = sorted(set(P))
    return max((P[(i+1) % len(P)]-P[i]) % d for i in range(len(P)))


def max_unit_gap(D, d):
    P = {x % d for x in D}
    return max(cyclic_gap({(u*x) % d for x in P}, d)
               for u in range(1, d) if gcd(u, d) == 1)


def check_refinement_example():
    # Three incomparable maximal proper divisors of v(16)=273=3*7*13.
    D, _, _ = make_singer(16, 2, 4)
    vals = {d: max_unit_gap(D, d) for d in (21, 39, 91)}
    assert vals == {21: 6, 39: 7, 91: 19}
    print('Refinement top-layer example q=16: M_21=6, M_39=7, M_91=19.')


def check_literal_scope_counterexample():
    # The headline phrase "any cyclic sets" is false without the ordered-
    # difference capacity: evenly spaced points have normalised max gap 1.
    for s in range(2, 1001):
        d, n = s*s, 1
        P = {i*s for i in range(s)}
        mu_num = d  # mu=d/s, so G/mu=s*G/d, kept rational/exact.
        assert len(P) == s and cyclic_gap(P, d) == s
        assert n*d == s*s
        assert Fraction(s*cyclic_gap(P, d), d) == 1
        # In particular the capacity n=1 fails: P is a subgroup, so each
        # nonzero difference in P (including gap value s) has s ordered pairs.
        if s <= 40:
            diff_counts = Counter((a-b) % d for a in P for b in P if a != b)
            assert diff_counts[s] == s
    print('Literal no-capacity theorem: arithmetic-progression counterexamples checked s<=1000.')


def check_fourier_negativity():
    # x^4(1-x)^4/(1+x^2)
    #   = x^6-4*x^5+5*x^4-4*x^2+4-4/(1+x^2).
    # Polynomial integration gives 22/7; the original integrand is positive,
    # hence 0<22/7-pi.  No numerical approximation of pi is used.
    integral_polynomial = (Fraction(1, 7)-Fraction(4, 6)+Fraction(5, 5)
                           -Fraction(4, 3)+Fraction(4, 1))
    assert integral_polynomial == Fraction(22, 7)
    energy_bound = 6-20/Fraction(22, 7)
    assert energy_bound == -Fraction(4, 11)
    print('Fourier certificate: 6-20/pi < 6-20/(22/7) = -4/11.')


def main():
    check_ramanujan()
    check_unit_cover()
    for q, p, m, dstar in [(4,2,2,7), (7,7,1,19), (9,3,2,13),
                            (32,2,5,151), (243,3,5,4561)]:
        D, fmod, emod = make_singer(q, p, m)
        v, k = q*q+q+1, q+1
        n = v//dstar
        f = [sum(a % dstar == x for a in D) for x in range(dstar)]
        P = [x for x in range(dstar) if f[x]]
        hist = Counter(f)
        assert sum(f) == k and len(P) == dstar-hist[0]
        assert sum(f[x]*(f[x]-1) for x in range(dstar)) == n-1
        print(f'q={q}: v={v}, k={k}, d*={dstar}, n={n}, base_mod={fmod}, cubic_mod={emod}')
        print(f'  D={D}')
        print(f'  fibre histogram={dict(sorted(hist.items()))}; s={len(P)}; P={P}')
        print('  nontrivial fibres='+str({x:f[x] for x in range(dstar) if f[x]>1}))
        print(f'  Stab(P)={stabiliser(P,dstar)}; ord_d(q)={multiplicative_order(q,dstar)}')
        if q == 7:
            check_support_vs_multiset(D, dstar, n, f, P)
            givenP = {0,8,10,12,13,15,18}
            assert {(2*x) % dstar for x in P} == givenP
            assert support_second_moment(givenP, dstar, 1) == 18
            assert support_second_moment(givenP, dstar, 4) == 20
            assert f[0] == 2 and 1-f[0] == -1 and 1-int(0 in P) == 0
            print('  support N_1,N_4 second moments=18,20 for unit-equivalent stated P;')
            print('  at occupied double fibre x=0: 1-1_P=0 but 1-f=-1.')
        if q == 4:
            assert len(P) == 4 and stabiliser(P, dstar) == [1,2,4]
            assert multiplicative_order(q,dstar) == 3
        if q == 9:
            assert len(stabiliser(P,dstar)) == 6
            assert multiplicative_order(q,dstar) == 3
        if q == 32:
            assert len(P) == 31 and hist[3] == 1 and hist[2] == 0
        if q == 243:
            assert len(P) == 241 and hist[4] == 1 and hist[3] == hist[2] == 0
    check_refinement_example()
    check_literal_scope_counterexample()
    check_fourier_negativity()
    print('All stated Singer fibre/support and stabiliser assertions passed.')


if __name__ == '__main__':
    main()
