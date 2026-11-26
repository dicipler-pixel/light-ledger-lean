#!/usr/bin/env python3
from fractions import Fraction
from itertools import combinations,product
import random
import sympy as sp
U=[0,6,11,13];V=[0,7,9,14]
grid={u^v:(r,c) for r,u in enumerate(U) for c,v in enumerate(V)}
pairs=list(combinations(range(16),2))
def rk(x):
 if x==0:return 0
 a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
 return 2 if ((a*d-b*c)&1) else 1
assert sum(rk(i^j)==1 for i,j in pairs)==72
assert sum(rk(i^j)==2 for i,j in pairs)==48
for i,j in pairs:
 r,c=grid[i];s,d=grid[j]
 assert (rk(i^j)==2)==(r==s or c==d)
C=sp.zeros(16)
for i,j in pairs:
 z=10 if rk(i^j)==1 else -9;C[i,j]=C[j,i]=z
poly=(36*sp.eye(16)-C).charpoly(sp.Symbol('x')).as_expr().factor()
print('grid/rank pairs 72/48; charpoly(L) =',poly)
assert poly==sp.Symbol('x')*(sp.Symbol('x')-8)**9*(sp.Symbol('x')-84)**6

def coef(i,j):return 10 if rk(i^j)==1 else -9
def direct(atoms,w):
 # X,Y,Z,M,P,O at labels 0,...,5.
 D=[[0 if i==j else 10**9 for j in range(6)] for i in range(6)]
 for u,v,z in [(0,5,w[0]),(1,5,w[1]),(1,2,w[2]),(3,5,w[3]),(3,4,w[4])]:D[u][v]=D[v][u]=z
 for k in range(6):
  for i in range(6):
   for j in range(6):D[i][j]=min(D[i][j],D[i][k]+D[k][j])
 q=0
 for i,j in pairs:
  u=next(z for z in range(6) if atoms[z]>>i&1)
  v=next(z for z in range(6) if atoms[z]>>j&1)
  q+=coef(i,j)*D[u][v]**2
 return q

def splits(atoms):
 X,Y,Z,M,P=atoms[:5]
 return [X,Y|Z,Z,M|P,P]
def gram(atoms):
 S=splits(atoms);G=[[0]*5 for _ in range(5)]
 for a in range(5):
  for b in range(5):
   for i,j in pairs:
    if (((S[a]>>i)^(S[a]>>j))&1) and (((S[b]>>i)^(S[b]>>j))&1):G[a][b]+=coef(i,j)
 return G

def gramq(atoms,w):
 G=gram(atoms)
 return sum(G[i][j]*w[i]*w[j] for i in range(5) for j in range(5))
def folding_check(atoms,w):
 G=gram(atoms)
 for signs in product((1,-1),repeat=5):
  a,b,c,d,e=w
  vals=[signs[0]*a,signs[1]*b,signs[1]*b+signs[2]*c,signs[3]*d,signs[3]*d+signs[4]*e,0]
  line=0
  for i,j in pairs:
   u=next(z for z in range(6) if atoms[z]>>i&1);v=next(z for z in range(6) if atoms[z]>>j&1)
   line+=coef(i,j)*(vals[u]-vals[v])**2
  correction=0
  for i in range(5):
   for j in range(i+1,5):
    nested=(i,j) in ((1,2),(3,4))
    active=signs[i]!=signs[j] if nested else signs[i]==signs[j]
    if active:correction+=4*G[i][j]*w[i]*w[j]
  assert direct(atoms,w)==line+correction
random.seed(8122)
for trial in range(30):
 lab=[random.randrange(6) for _ in range(16)]
 for z in range(6):lab[z]=z
 random.shuffle(lab)
 atoms=[sum(1<<i for i,z in enumerate(lab) if z==k) for k in range(6)]
 w=[Fraction(random.randrange(8),random.randrange(1,5)) for _ in range(5)]
 assert direct(atoms,w)==gramq(atoms,w)
 if trial<12:folding_check(atoms,w)
print('direct distance == cut Gram: 30 exact rational maps')
print('folding, both nested pairs: 12 maps x 32 signings = 384 exact identities')
