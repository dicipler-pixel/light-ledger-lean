#!/usr/bin/env python3
"""Build a Singer (v,k,1) difference set for prime q from scratch (trace-zero
hyperplane in GF(q^3)), certify it, and compute
    M(q) = max over proper d|v, u0 in (Z/d)^x  of  cyc_d(u0 * D mod d)
with cyc_d = largest cyclic distance between consecutive residues (gap length).
Validated against PROJECTION_TABLE.md on small primes; then used on q=277,409."""
import sys, math, re, time

def factor(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d += 1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f

class GFq3:
    def __init__(self,q,B,C):
        self.q,self.B,self.C=q,B,C
    def mul(self,a,b):
        q,B,C=self.q,self.B,self.C
        a0,a1,a2=a; b0,b1,b2=b
        c0=a0*b0; c1=a0*b1+a1*b0; c2=a0*b2+a1*b1+a2*b0
        c3=a1*b2+a2*b1; c4=a2*b2
        r0=c0-C*c3; r1=c1-B*c3-C*c4; r2=c2-B*c4
        return (r0%q, r1%q, r2%q)
    def pow(self,a,e):
        r=(1,0,0)
        while e:
            if e&1: r=self.mul(r,a)
            a=self.mul(a,a); e>>=1
        return r

def find_cubic(q):
    for B in range(q):
        for C in range(1,q):
            if all((x*x*x+B*x+C)%q for x in range(q)):
                return B,C
    return None

def primitive(q,F,order):
    for cand in [(0,1,0),(1,1,0),(0,1,1),(1,0,1),(2,1,0),(1,1,1)]:
        if all(x<q for x in cand):
            g=cand
            if g==(0,0,0): continue
            if all(F.pow(g,order//r)!=(1,0,0) for r in factor(order)):
                return g
    for a0 in range(q):
        for a1 in range(q):
            for a2 in range(q):
                g=(a0,a1,a2)
                if g==(0,0,0): continue
                if all(F.pow(g,order//r)!=(1,0,0) for r in factor(order)):
                    return g
    return None

def singer_set(q):
    v=q*q+q+1
    bc=find_cubic(q)
    if bc is None: return None
    F=GFq3(q,*bc); order=q**3-1
    g=primitive(q,F,order)
    if g is None: return None
    D=[]; a=(1,0,0)
    tr=lambda t:(t[0]+t[1]+t[2])%q
    for i in range(v):
        if tr(a)==0: D.append(i)
        a=F.mul(g,a)
    return D

def gap_len(S,d):
    pts=sorted({x%d for x in S})
    if d==1 or len(pts)==d: return 0
    return max((pts[(i+1)%len(pts)]-pts[i])%d for i in range(len(pts)))

def M_of(q,D,cutoff=None):
    v=q*q+q+1; best,arg=0,None
    for d in sorted([x for x in range(2,v) if v%x==0]):
        proj=[x%d for x in D]
        c=0
        if d>200000 and cutoff is not None: pass
        for u in range(1,d):
            if math.gcd(u,d)==1:
                gl=gap_len([u*x for x in proj],d)
                if gl>c: c=gl
                if c>=v: break
        if c>best: best,arg=c,d
    return best,arg

def certify(q,D):
    v,k=q*q+q+1,q+1
    if len(set(D))!=k: return 'size %d != %d'%(len(set(D)),k)
    diffs=set()
    for a in D:
        for b in D:
            if a!=b: diffs.add((a-b)%v)
    if len(diffs)!=v-1 or 0 in diffs: return 'differences not Z_v minus 0'
    return 'OK'

if __name__=='__main__':
    qs=[int(x) for x in sys.argv[1:]] or [2,3,5,7,11,13,17,19,23,29,31]
    for q in qs:
        t=time.time()
        D=singer_set(q)
        if D is None:
            print(q,'no construction'); continue
        cert=certify(q,D)
        M,arg=M_of(q,D)
        print('q=%-4d v=%-7d |D|=%-4d cert=%-28s M=%d (argmax d=%s)  %.1fs'%(
            q,q*q+q+1,len(D),cert,M,arg,time.time()-t))
