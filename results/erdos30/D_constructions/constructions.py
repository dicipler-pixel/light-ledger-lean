#!/usr/bin/env python3
"""Explicit Singer and Bose--Chowla Sidon sets; exact integer arithmetic only.

Finite fields are represented by integers encoding polynomial coefficients.
No floating point operations are used.  We enumerate every unit multiplier and
all cyclic rotations, minimizing the diameter of the resulting integer ruler.
"""
from __future__ import annotations
import argparse, itertools, json, math, time
from functools import lru_cache
from pathlib import Path
from sympy import ZZ
from sympy.polys.galoistools import gf_irreducible_p


def prime_factors(n: int) -> list[int]:
    ans = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            ans.append(d)
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        ans.append(n)
    return ans


class PrimeField:
    def __init__(self, p: int):
        self.p, self.q, self.modulus = p, p, [0, 1]  # representative modulus x
        self.zero, self.one = 0, 1
        self.description = f"F_{p}"
    def add(self, a,b): return (a+b) % self.p
    def neg(self, a): return (-a) % self.p
    def mul(self, a,b): return (a*b) % self.p
    def pow(self, a,e):
        if e < 0: raise ValueError(e)
        ans = 1
        while e:
            if e & 1: ans = self.mul(ans,a)
            a = self.mul(a,a); e >>= 1
        return ans
    def inv(self,a): return self.pow(a,self.p-2)
    def decode(self,a): return (a,)
    def encode(self,cs): return cs[0]


class PolyField:
    """Monic polynomial extension, modulus coefficients low-to-high."""
    def __init__(self, base, modulus):
        self.base, self.modulus, self.degree = base, tuple(modulus), len(modulus)-1
        assert modulus[-1] == base.one
        self.Q, self.q = base.q, base.q ** self.degree
        self.description = f"F_{self.q}"
        # The integer encoding of the zero tuple is always zero.
        self.zero = 0
        self.one = self.encode([base.one] + [base.zero]*(self.degree-1))
        self._add = lru_cache(maxsize=None)(self._add_uncached)
        self._mul = lru_cache(maxsize=None)(self._mul_uncached)
    def decode(self,a):
        out=[]
        for _ in range(self.degree):
            a,r=divmod(a,self.Q); out.append(r)
        assert a == 0
        return tuple(out)
    def encode(self,cs):
        ans=0
        for c in reversed(tuple(cs)):
            ans = ans*self.Q+c
        return ans
    def const(self,a): return self.encode([a]+[0]*(self.degree-1))
    def _add_uncached(self,a,b):
        aa,bb=self.decode(a),self.decode(b)
        return self.encode([self.base.add(x,y) for x,y in zip(aa,bb)])
    def add(self,a,b): return self._add(a,b)
    def neg(self,a):
        return self.encode([self.base.neg(x) for x in self.decode(a)])
    def _mul_uncached(self,a,b):
        aa,bb=self.decode(a),self.decode(b); d=self.degree
        raw=[0]*(2*d-1)
        for i,x in enumerate(aa):
            for j,y in enumerate(bb):
                raw[i+j]=self.base.add(raw[i+j],self.base.mul(x,y))
        for i in range(2*d-2,d-1,-1):
            c=raw[i]
            if c:
                for j in range(d):
                    raw[i-d+j]=self.base.add(raw[i-d+j],
                                      self.base.neg(self.base.mul(c,self.modulus[j])))
        return self.encode(raw[:d])
    def mul(self,a,b): return self._mul(a,b)
    def pow(self,a,e):
        if e < 0: raise ValueError(e)
        ans=self.one
        while e:
            if e & 1: ans=self.mul(ans,a)
            a=self.mul(a,a); e >>= 1
        return ans
    def inv(self,a): return self.pow(a,self.q-2)


def base_field(p:int,m:int):
    if m == 1:
        return PrimeField(p),[1]  # prime-base marker, not an extension modulus
    # Deterministically enumerate monic polynomials (coefficients high-to-low
    # for SymPy's irreducibility test), then store them low-to-high.
    for tail in itertools.product(range(p),repeat=m):
        if tail[0] == 0:  # constant coefficient is first in our ordering below
            continue
        low=list(tail)+[1]
        high=list(reversed(low))
        if gf_irreducible_p(high,p,ZZ):
            F=PolyField(PrimeField(p),low)
            return F,low
    raise AssertionError('no irreducible polynomial')


def extension(base,degree:int):
    # A quadratic/cubic over a field is irreducible iff it has no root.
    zero=base.zero if hasattr(base,'zero') else 0
    for lowtail in itertools.product(range(base.q),repeat=degree):
        if lowtail[0] == zero:
            continue
        low=list(lowtail)+[1]
        rooted=False
        for z in range(base.q):
            val=zero
            for c in reversed(low):
                val=base.add(base.mul(val,z),c)
            if val == zero:
                rooted=True; break
        if not rooted:
            return PolyField(base,low)
    raise AssertionError('no irreducible polynomial')


def primitive(F):
    order=F.q-1
    fac=prime_factors(order)
    for a in range(2,F.q):
        if F.pow(a,order) != F.one: continue
        if all(F.pow(a,order//r) != F.one for r in fac):
            return a
    raise AssertionError('no primitive element')


def check_integer_sidon(A):
    A=sorted(A); k=len(A)
    diffs=set()
    for i,a in enumerate(A):
        for b in A[:i]:
            d=a-b
            assert d > 0 and d not in diffs, ('integer difference collision',A,d)
            diffs.add(d)
    assert len(diffs)==k*(k-1)//2
    sums=set()
    for i,a in enumerate(A):
        for b in A[:i+1]:
            s=a+b
            assert s not in sums, ('integer sum collision',A,s)
            sums.add(s)
    assert len(sums)==k*(k+1)//2
    return len(diffs),len(sums)


def cyclic_best(D,v):
    """Exhaustively scan units t and translations. Return best zero/one rulers."""
    D=tuple(sorted(D)); k=len(D)
    best=None; nunits=0; ntied=0; unit1_diameter=None
    for u in range(1,v):
        if math.gcd(u,v) != 1: continue
        nunits+=1
        arr=sorted((u*d)%v for d in D)
        gaps=[(arr[(i+1)%k]-arr[i])%v for i in range(k)]
        diameter=v-max(gaps)
        if u == 1: unit1_diameter=diameter
        if best is None or diameter < best[0]:
            best=(diameter,u,arr,gaps); ntied=1
        elif diameter == best[0]:
            ntied+=1
    assert best is not None
    diameter,u,arr,gaps=best
    j=max(range(k),key=lambda i:gaps[i])
    start=arr[(j+1)%k]
    residues=sorted((x-start)%v for x in arr)
    assert residues[0]==0 and residues[-1]==diameter
    assert v-max((residues[(i+1)%k]-residues[i])%v for i in range(k))==diameter
    witness=[x+1 for x in residues]
    nd,ns=check_integer_sidon(witness)
    return dict(period=v,size=k,unit_multipliers_checked=nunits,
                tied_best_multipliers=ntied,unit1_diameter=unit1_diameter,
                best_unit=u,best_start=start,best_residues=residues,
                witness=witness,diameter=diameter,N=diameter+1,
                integer_differences=nd,integer_sums=ns)


def finish_singer(base,E,theta,D,v):
    # Independent modular verification of the complete Singer certificate.
    q=base.q
    assert len(D)==q+1, (q,len(D),D)
    seen=set()
    for a in D:
        for b in D:
            if a != b:
                d=(a-b)%v
                assert d and d not in seen, ('Singer modular collision',q,d)
                seen.add(d)
    assert len(seen)==v-1 and seen==set(range(1,v))
    out=cyclic_best(D,v)
    out.update(construction='Singer trace-zero hyperplane',q=q,
               base_modulus=list(base.modulus),extension_modulus=list(E.modulus),
               primitive_element=theta,original_D=D,
               modular_ordered_differences=len(seen))
    return out


def singer(base):
    q=base.q; v=q*q+q+1; E=extension(base,3); theta=primitive(E)
    D=[]; x=E.one
    for i in range(v):
        tr=E.add(x,E.add(E.pow(x,q),E.pow(x,q*q)))
        if tr == E.zero: D.append(i)
        x=E.mul(x,theta)
    # theta^v generates F_q^*, hence generally is not 1; theta^(v(q-1))=1.
    assert E.pow(x,q-1) == E.one
    return finish_singer(base,E,theta,D,v)


def bose(base):
    q=base.q; v=q*q-1; E=extension(base,2); theta=primitive(E)
    logs={}; x=E.one
    for i in range(v):
        assert x not in logs
        logs[x]=i; x=E.mul(x,theta)
    assert x == E.one and len(logs)==v
    D=[]
    for a in range(q):
        z=E.add(theta,E.const(a))
        assert z in logs
        D.append(logs[z])
    assert len(set(D))==q
    sums=set()
    for i,a in enumerate(D):
        for b in D[:i+1]:
            s=(a+b)%v
            assert s not in sums, ('Bose modular sum collision',q,s)
            sums.add(s)
    assert len(sums)==q*(q+1)//2
    out=cyclic_best(D,v)
    out.update(construction='Bose--Chowla logarithmic set',q=q,
               base_modulus=list(base.modulus),extension_modulus=list(E.modulus),
               primitive_element=theta,original_D=D,
               modular_pair_sums=len(sums))
    return out


def prime_power_decomposition(q):
    for p in range(2,q+1):
        if q%p==0:
            n=q; m=0
            while n%p==0: n//=p; m+=1
            assert n==1
            return p,m
    raise ValueError(q)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--qmax',type=int,default=27)
    ap.add_argument('--q',type=int,action='append')
    ap.add_argument('--out',default='constructions.json')
    args=ap.parse_args()
    qs=args.q or [q for q in range(2,args.qmax+1) if is_prime_power(q)]
    results=[]
    for q in qs:
        p,m=prime_power_decomposition(q)
        for kind,fun in [('Singer',singer),('Bose-Chowla',bose)]:
            t=time.monotonic_ns(); base,bmod=base_field(p,m)
            out=fun(base); out.update(p=p,m=m,prime_base_modulus=bmod)
            out['elapsed_ms']=(time.monotonic_ns()-t)//1000000
            results.append(out)
            print(kind,q,'k',out['size'],'v',out['period'],
                  'N*',out['N'],'unit',out['best_unit'],
                  'D0',out['original_D'],'ms',out['elapsed_ms'],flush=True)
            Path(args.out).write_text(json.dumps(results,indent=2)+'\n')

def is_prime_power(q):
    if q<2:return False
    for p in range(2,math.isqrt(q)+1):
        if q%p==0:
            while q%p==0:q//=p
            return q==1
    return True

if __name__=='__main__': main()
