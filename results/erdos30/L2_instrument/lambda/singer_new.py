#!/usr/bin/env python3
"""Construct and CERTIFY a Singer difference set for a prime q beyond the certified data (q>256).

Field GF(q^3) = GF(q)[x]/(f), f monic cubic with no root mod q (so irreducible).  With g a
primitive root and zeta = g^(q-1) (order v = q^2+q+1 exactly), the classic Singer set is
    D = { i in [0,v) : L(zeta^i) = 0 },   L(a0+a1 x+a2 x^2) = a0+a1+a2,
which has |D| = q+1 and all k(k-1) = v-1 nonzero differences distinct.

Certification (all integer arithmetic, no field algebra assumed): |D| = q+1 and the multiset of
d_i - d_j (i != j) is exactly {1,...,v-1} with multiplicity one.  If that check passes, D is a
(v,q+1,1) perfect difference set, whatever the construction did.
"""
import sys, time
from collections import Counter

def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def make_field(q):
    """Find an irreducible monic cubic f = x^3 + b x + c and return multiply(a,b)."""
    for c in range(1, q):
        for b in range(0, q):
            ok = True
            for x in range(q):
                if (x * x * x + b * x + c) % q == 0:
                    ok = False
                    break
            if ok:
                f = (b, c)
                break
        else:
            continue
        break
    b, c = f

    def mul(u, w):
        u0, u1, u2 = u
        w0, w1, w2 = w
        # (u0+u1 x+u2 x^2)(w0+w1 x+w2 x^2) mod (x^3 + b x + c), x^3 = -b x - c, x^4 = -b x^2 - c x
        c0 = u0 * w0
        c1 = u0 * w1 + u1 * w0
        c2 = u0 * w2 + u1 * w1 + u2 * w0
        c3 = u1 * w2 + u2 * w1
        c4 = u2 * w2
        r0 = (c0 - c * c3) % q
        r1 = (c1 - c * c4 - b * c3) % q
        r2 = (c2 - b * c4) % q
        return (r0, r1, r2)

    return mul, f


def singer(q, verbose=True):
    v = q * q + q + 1
    mul, f = make_field(q)
    order = q ** 3 - 1
    fac = factor(order)
    one = (1, 0, 0)

    def power(u, e):
        r = one
        while e:
            if e & 1:
                r = mul(r, u)
            u = mul(u, u)
            e >>= 1
        return r

    g = None
    for cand in range(2, q + 2):
        u = (cand % q, 1 % q, 0)
        if u == one:
            continue
        if all(power(u, order // p) != one for p in fac):
            g = u
            break
    assert g is not None, 'no primitive root found'
    zeta = power(g, q - 1)
    assert power(zeta, v) == one
    D = []
    y = one
    for i in range(v):
        if (y[0] + y[1] + y[2]) % q == 0:
            D.append(i)
        y = mul(y, zeta)
    if verbose:
        print(f'q={q} v={v} |D|={len(D)} (want {q+1})  field f=(b,c)={f}', flush=True)
    return D, v


def certify(D, v, k, verbose=True):
    if len(D) != k:
        return False, 'size'
    seen = bytearray(v)
    cnt = 0
    for i in range(k):
        di = D[i]
        for j in range(k):
            if i == j:
                continue
            d = (D[j] - di) % v
            if d == 0:
                return False, 'zero difference'
            if seen[d]:
                return False, f'duplicate difference {d}'
            seen[d] = 1
            cnt += 1
    if cnt != v - 1 or sum(seen) != v - 1:
        return False, f'count {cnt}'
    return True, f'all {cnt} nonzero differences distinct'


if __name__ == '__main__':
    for q in [int(a) for a in sys.argv[1:]] or [257]:
        t0 = time.time()
        D, v = singer(q)
        ok, msg = certify(D, v, q + 1)
        print(f'  certify q={q}: {ok}  {msg}   [{time.time()-t0:.1f}s]')
        import json
        json.dump({'q': q, 'v': v, 'k': q + 1, 'D': D, 'certified': bool(ok)},
                  open(f'singer_{q}.json', 'w'))
