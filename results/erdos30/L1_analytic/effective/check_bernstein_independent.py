"""Independent re-derivation of m3's round-3 Bernstein certificate.
Nothing imported from the member's code: plain dicts, Fractions.
Claim: for all t >= T1,  F(t) <= (t^2 + g t + C)^2
where F(t) = (t^4-1) + ab*K + 2g t^3 (1 + u/2 - u^2/8 + u^3/16) + eps,
      K = t^2 + beta t + D_in,  u = (K/t^2)(1-t^-4) - 1,  g = gamma_up.
Proof form: with v = T1/t,  v^emax * D(t) =: A(v) >= 0 on [0,1] via Bernstein.
"""
from fractions import Fraction as F
import sys

m, L = 1024, 12
a = F(349525, 262144)
b = F(1172814639933515173834491879581015223161385476153,
      1759218604441600000000000000000000000000000000000)
ab = a*b
g  = F(9428094912, 10**10)
T1 = F(int(sys.argv[1]) if len(sys.argv)>1 else 35)
C  = F(int(sys.argv[2]) if len(sys.argv)>2 else 4483, 10**4)
beta = F(int(sys.argv[3]),10**4) if len(sys.argv)>3 else g
D_in = F(int(sys.argv[4]),10**4) if len(sys.argv)>4 else F(4486,10**4)
N0 = int(T1)**4
h0 = F(14142,10**4)*T1**3*(1-F(1,N0))
eps = b*m*m/(4*(h0 - F(m,2)))
print(f"T1={T1} C={C} eps={float(eps):.6f}")

def add(*Ps):
    o={}
    for P in Ps:
        for e,c in P.items(): o[e]=o.get(e,F(0))+c
    return {e:c for e,c in o.items() if c}
def mul(P,Q):
    o={}
    for e1,c1 in P.items():
        for e2,c2 in Q.items(): o[e1+e2]=o.get(e1+e2,F(0))+c1*c2
    return {e:c for e,c in o.items() if c}
def sc(P,k): return {e:c*k for e,c in P.items() if c*k}
def pw(P,n):
    o={0:F(1)}
    for _ in range(n): o=mul(o,P)
    return o
one={0:F(1)}
tp=lambda n: {n:F(1)}

K = add(tp(2), sc(tp(1),beta), sc(one,D_in))
u = add(sc(u1:=mul(K,tp(-2)),F(1)), sc(mul(K,tp(-6)),F(-1)), sc(one,F(-1)))
ser = add(one, sc(u,F(1,2)), sc(pw(u,2),F(-1,8)), sc(pw(u,3),F(1,16)))
Fb = add(tp(4), sc(one,F(-1)), sc(K,ab), sc(mul(tp(3),ser),2*g), sc(one,eps))
target = pw(add(tp(2), sc(tp(1),g), sc(one,C)), 2)
D = add(target, sc(Fb,F(-1)))
emin, emax = min(D), max(D)
deg = emax-emin
A = [D.get(emax-j, F(0))*T1**(emax-j) for j in range(deg+1)]
print(f"exponents of D: {emin}..{emax}, degree in v = {deg}")

# independent identity check at several t
for tv in (F(35), F(70), F(350), F(3500)):
    lhs = sum(c*(T1/tv)**j for j,c in enumerate(A))
    rhs = sum(c*tv**e for e,c in D.items())*(T1/tv)**emax
    assert lhs==rhs, (tv,lhs,rhs)
print("identity v^emax D(T1/v) = A(v) verified exactly at t = 35,70,350,3500")

# Bernstein coefficients: b_k = sum_{j<=k} a_j C(k,j)/C(n,j); A>=0 on [0,1] if all b_k>=0
from math import comb
n=len(A)-1
bcoef=[]
for k in range(n+1):
    s=F(0)
    for j in range(k+1):
        s += A[j]*F(comb(k,j), comb(n,j))
    bcoef.append(s)
neg=[(k,c) for k,c in enumerate(bcoef) if c<0]
print(f"Bernstein degree {n}: {len(neg)} negative coefficients out of {n+1}")
print("exact rational minimum Bernstein coefficient:", min(bcoef), "=", float(min(bcoef)))
print("=> F(t) <= (t^2+g t+C)^2 for all t >= T1 :", len(neg)==0)
# sanity: check the inequality numerically at the boundary and beyond
import math
def Fnum(t):
    K_=t*t+float(beta)*t+float(D_in)
    uu=(K_/(t*t))*(1-t**-4)-1
    return t**4-1+float(ab)*K_+2*float(g)*t**3*(1+uu/2-uu**2/8+uu**3/16)+float(eps)
def Tnum(t): return (t*t+float(g)*t+float(C))**2
for t in (35,36,50,100,1e3,1e6):
    print(f"   t={t:>8}: F={Fnum(t):.6e}  target={Tnum(t):.6e}  slack={(Tnum(t)-Fnum(t))/Tnum(t):.3e}")
