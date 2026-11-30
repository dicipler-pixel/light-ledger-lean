from fractions import Fraction as F
from math import gcd, cos, sin, pi
from itertools import product
import random

print("=== A. m1: c_r = sinc(lambda/2) for nu_r = U[r-1/2,r+1/2] (exact quadrature-free check) ===")
# E exp(i lam (S-r)) for S uniform on [r-1/2, r+1/2] is int_{-1/2}^{1/2} e^{i lam t} dt = sin(lam/2)/(lam/2).
# check numerically with fine midpoint quadrature for several r, lam
import numpy as np
def cr_numeric(lam, N=2000000):
    t = (np.arange(N)+0.5)/N - 0.5
    return np.mean(np.exp(1j*lam*t))
for lam in [1.0, 3*pi, 9.0]:
    v = cr_numeric(lam)
    print(f"  lam={lam:.6f} numeric c={v.real:+.12f}{v.imag:+.2e}i  sinc={np.sinc(lam/(2*pi)) if False else sin(lam/2)/(lam/2):+.12f}")

print()
print("=== B. m1: Toeplitz form (1-c)I + cJ from block-uniform laws, brute force over random a ===")
random.seed(1)
for c in [-0.217233628211, -0.2, 0.3]:
    h = 5
    # E|sum_{j=0..h} a_j Z_j|^2 with Cov(Z_j,Z_k)=c for j!=k, 1 for j=k (from phi(r-s)=c for r!=s)
    for trial in range(3):
        a = [complex(random.uniform(-1,1), random.uniform(-1,1)) for _ in range(h+1)]
        lhs = 0
        for j in range(h+1):
            for k in range(h+1):
                cov = 1.0 if j==k else c
                lhs += (a[j]*a[k].conjugate()*cov).real
        rhs = (1-c)*sum(abs(x)**2 for x in a) + c*abs(sum(a))**2
        assert abs(lhs-rhs) < 1e-12, (lhs,rhs)
    # eigen check of all-ones: value = sum_j,k a_j a_k cov = h+1 + (h+1)h c... 
# all-ones energy
for h in [4,5,8,12]:
    cmin = -0.2172336282112216574082793255625
    E = sum((1.0 if j==k else cmin) for j in range(h+1) for k in range(h+1))
    print(f"  h={h}: brute E(all-ones)={E:+.12f}  formula (h+1)(1+hc)={(h+1)*(1+h*cmin):+.12f}")

print()
print("=== C. m1: sqrt(2)tiling: sum_r g(x-r) with g(t)=(1-|t|)_+ equals 1 ===")
bad=0
for i in range(20001):
    x = i/1000.0
    s = sum(max(0.0, 1-abs(x-r)) for r in range(-3, 40))
    if abs(s-1) > 1e-12: bad += 1
print("  violations:", bad)
print("  min over lam of sinc(lam/2):", min(sin(x)/x for x in np.linspace(3,5,200001)))

print()
print("=== D. m8: (avg) identity, INDEPENDENT brute force over u ===")
def units(d):
    return [u for u in range(1,d) if gcd(u,d)==1]
def coverage(u, P, d, r):
    C = []
    for a in range(d):
        C.append(sum(1 for j in range(r) if ((u*(a+j))%d) in P))  # careful: window in uP
    return C
def coverage2(u, P, d, r):
    # uP = {u*x}. window {a,...,a+r-1}. count x in P with u*x in window
    C=[0]*d
    uP = set((u*x)%d for x in P)
    for a in range(d):
        C[a] = sum(1 for j in range(r) if (a+j)%d in uP)
    return C

def check_avg(d, P, r, verbose=False):
    P=set(P); s=len(P)
    # RHS of (avg)
    A={}
    for x in P:
        for y in P:
            if x==y: continue
            g = gcd((y-x)%d, d)
            A[g]=A.get(g,0)+1
    rhs_q = F(0)
    tot = 0
    us = units(d)
    for u in us:
        C = coverage2(u,P,d,r)
        tot += sum(c*c for c in C)
    Qbar = F(tot, len(us))
    alt = F(s*r)
    for g,Ag in A.items():
        if g>=d: continue
        Tg = sum(r-h for h in range(1,r) if gcd(h,d)==g)
        phi = lambda m: sum(1 for k in range(1,m+1) if gcd(k,m)==1)
        alt += F(2*Ag*Tg, phi(d//g))
    return Qbar, alt, s, A

tests = 0
for d in [9,10,12,15,16,18,21,25,27,30]:
    us = units(d)
    for trial in range(6):
        s = random.randint(3, min(8,d-1))
        P = random.sample(range(d), s)
        for r in [2,3,4,5]:
            Qb, alt, s2, A = check_avg(d,P,r)
            assert Qb == alt, (d,P,r,Qb,alt)
            tests += 1
print("  (avg) identity exact matches:", tests)

print()
print("=== E. m8: criterion (E) sign, and the q=7 case ===")
# D = {8,15,19,38,48,50,51,56} in Z/57
v=57; k=8
D=[8,15,19,38,48,50,51,56]
# Singer check: every nonzero residue mod 57 exactly once as y-x
cnt={}
for x in D:
    for y in D:
        if x!=y:
            r=(y-x)%v
            cnt[r]=cnt.get(r,0)+1
print("  is Singer (v=57,k=8,lam=1):", all(cnt.get(r,0)==1 for r in range(1,v)), "| #residues hit:", len(cnt))
d=19
f={}
for x in D:
    f[x%d]=f.get(x%d,0)+1
P=sorted(f)
print("  support mod 19:", P, "| fibre sizes:", sorted(f.values()), "| s =", len(P))
print("  sum f(f-1) =", sum(c*(c-1) for c in f.values()))
for r in [2,3,4]:
    C1 = coverage2(1,P,d,r); C4 = coverage2(4,P,d,r)
    print(f"  r={r}: u=1: F={sum(C1)} Q={sum(c*c for c in C1)} | u=4: F={sum(C4)} Q={sum(c*c for c in C4)} | thr=(r+1)Fs-rd={ (r+1)*sum(C1)*len(P) - r*d }")
# every unit empty 3-window?
for u in units(d):
    C = coverage2(u,P,d,3)
    assert min(C)==0, u
print("  every unit has an empty 3-window: True ; min forward gap per unit:")
gaps=[]
for u in units(d):
    uP = sorted((u*x)%d for x in P)
    g = max((uP[(i+1)%len(uP)]-uP[i])%d for i in range(len(uP)))
    gaps.append(g)
print("   G(uP) over units:", sorted(set(gaps)), "max =", max(gaps))
