#!/usr/bin/env python3
"""Exact verifier for the m=64,L=4,R=8 vector-smoothing certificate."""
from fractions import Fraction as F
import json, math
from pathlib import Path
D=json.loads(Path(__file__).with_name('certificate_data.json').read_text())
m,L,R,DL,DW=(D[x] for x in ('m','L','R','DL','DW'));n=m*L
lam=[F(x,DL) for x in D['lambda_ints']]
p=[]
for h0 in D['half_ints']:
    den=2*sum(h0);h=[F(x,den) for x in h0]
    p.append(h+h[::-1])
eta=F(D['eta_num'],D['eta_den'])
w=[[F(x,DW)+eta for x in row] for row in D['w_ints']]
assert len(lam)==len(p)==len(w)==R and sum(lam)==1 and min(lam)>0
for x in p:
    assert len(x)==m and min(x)>=0 and sum(x)==1 and x==x[::-1]
for x in w: assert len(x)==n
slacks=[]
for q in range(n+1):
    cover=F(0)
    for r in range(R):
        for i in range(m):
            j=q+i
            cover+=lam[r]*p[r][i]*(w[r][j] if j<n else F(1))
    slacks.append(cover-1)
assert min(slacks)>=0 and slacks[-1]==0
# Verify that eta is exactly the common rational-repair increment.
# Reconstruct raw coverage by subtracting eta from every non-tail summand.
needed=F(0)
for q in range(n):
    raw=F(0);rho=F(0)
    for r in range(R):
        for i in range(m):
            if q+i<n:
                raw+=lam[r]*p[r][i]*(w[r][q+i]-eta)
                rho+=lam[r]*p[r][i]
            else: raw+=lam[r]*p[r][i]
    if rho: needed=max(needed,(1-raw)/rho)
assert eta==max(F(0),needed)
a=m*sum(lam[r]*sum(x*x for x in p[r]) for r in range(R))
b=1+2*(sum(lam[r]*sum(x*x for x in w[r]) for r in range(R))/m-L)
G=5*a/7+7*b/5
assert 1<a<2 and F(3,5)<b<F(677,1000) and b>0
assert a*b<F(943,1000)**2
assert G<F(1885868,1000000)
assert G<F(188587,100000)
print('covering inequalities:',len(slacks),'verified; minimum slack =',min(slacks))
print('a =',a);print('b =',b)
print('ab =',a*b,'=',float(a*b))
print('G = (5a/7)+(7b/5) =',G,'=',float(G))
print('(943/1000)^2-ab =',F(943,1000)**2-a*b)
print('1.886-G =',F(943,500)-G)
print('sqrt(ab), informational floating decimal only:',math.sqrt(float(a*b)))

gamma0=F(188587,100000);gamma=F(18859,10000);old=F(188607,100000)
assert gamma<old
# The H-rounding loss is at most 64*b<43.328<44.
assert 64*b<44
# For k>=20000, sqrt(k)>=141 and k^(3/2)>=2820000.
# Thus (gamma-gamma0)*k^(3/2)>=84.6>44.
assert (gamma-gamma0)*(20000*141)==F(423,5)
assert F(423,5)>44
print('sharp O(1) coefficient bound: G < 1885868/1000000 = 1.885868')
print('no-error diameter coefficients: gamma0 =',gamma0,'gamma =',gamma,'<',old)
print('64b < 44, and the extra margin at k=20000 is at least 84.6')
