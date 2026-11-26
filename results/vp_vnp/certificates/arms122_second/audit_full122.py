#!/usr/bin/env python3
"""Independent Burnside and direct-distance checks for empty122_certificate."""
from itertools import permutations,product
from fractions import Fraction
import random,subprocess
U=[0,6,11,13]; V=[0,7,9,14]
mat_to_grid={u^v:4*r+c for r,u in enumerate(U) for c,v in enumerate(V)}
geo=[]
for rp in permutations(range(4)):
 if rp[0]!=0:continue
 for cp in permutations(range(4)):
  if cp[0]!=0:continue
  geo.append(tuple(4*rp[r]+cp[c] for r in range(4) for c in range(4)))
base=geo[:]
for p in base:
 geo.append(tuple(p[4*c+r] for r in range(4) for c in range(4)))
assert len(geo)==72
idlab=tuple(range(6)); swap=(0,3,4,1,2,5)
target=63 # all labels 0..5 are used; cell zero is centre label 5

def count_fixed(p,q):
 # Fixed maps in a q-stable allowed-label subset T; cell zero has X label 0.
 cycles=[];seen=set()
 for i in range(16):
  if i in seen:continue
  cyc=[];j=i
  while j not in seen:
   seen.add(j);cyc.append(j);j=p[j]
  cycles.append(cyc)
 def F(T):
  ans=1
  for cyc in cycles:
   L=len(cyc)
   # q^L, computed from labels rather than assumed geometrically.
   vals=[]
   for start in range(6):
    if not (T>>start)&1:continue
    z=start;inside=True
    for _ in range(L):
     z=q[z]
     if not ((T>>z)&1):inside=False
    if inside and z==start: vals.append(start)
   if 0 in cyc:
    if not (T&32):return 0
    z=5
    for _ in range(L):z=q[z]
    if z!=5:return 0
    vals=[5]
   ans*=len(vals)
   if not ans:return 0
  return ans
 # Inclusion-exclusion over missing labels; cell zero already supplies centre label 5.
 ans=0
 for subset in range(1<<6):
  if not(subset&32):continue
  missing=(target^subset).bit_count()
  if subset&~target:continue
  ans+=(-1)**missing*F(subset)
 return ans

total=0
for p in geo:
 for q in (idlab,swap): total+=count_fixed(p,q)
print('Burnside fixed-action sum:',total,'actions:',2*len(geo))
assert total%144==0
print('Burnside orbits:',total//144,'expected scanner 2286045003')
assert total//144==2286045003

# Direct 16-matrix tree distance form versus split Gram form, in original matrix ids.
PAIRS=[(i,j) for i in range(16) for j in range(i+1,16)]
def rk(x):
 if x==0:return 0
 a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
 return 2 if ((a*d-b*c)&1) else 1
C=[{(i,j):(10 if rk(i^j)==1 else -9) for i,j in PAIRS}][0]
def psi(a,b):
 return sum(c for (i,j),c in C.items() if ((a>>i)&1 and (b>>j)&1) or ((a>>j)&1 and (b>>i)&1))
def phi(a):return psi(a,65535^a)
def direct(atoms,w):
 # atoms labelled X,Y,Z,M,P, all nonempty; O empty.
 dist=[[0]*6 for _ in range(6)] # X,Y,Z,M,P,O
 a,b,c,d,e=w
 edges=[(0,5,a),(1,5,b),(1,2,c),(3,5,d),(3,4,e)]
 for u,v,z in edges:dist[u][v]=dist[v][u]=z
 for k in range(6):
  for i in range(6):
   for j in range(6):
    if dist[i][k]+dist[k][j]<dist[i][j] or (i!=j and dist[i][j]==0):
     # only relax nontrivially; initial off diagonal zeros are infinity
     pass
 inf=10**9;D=[[0 if i==j else inf for j in range(6)] for i in range(6)]
 for u,v,z in edges:D[u][v]=D[v][u]=z
 for k in range(6):
  for i in range(6):
   for j in range(6):D[i][j]=min(D[i][j],D[i][k]+D[k][j])
 ans=0
 for (i,j),coef in C.items():
  u=v=None
  for z in range(6):
   if atoms[z]>>i&1:u=z
   if atoms[z]>>j&1:v=z
  ans+=coef*D[u][v]**2
 return ans

def gramq(atoms,w):
 X,Y,Z,M,P=atoms[:5];S=[X,Y|Z,Z,M|P,P];G=[[0]*5 for _ in range(5)]
 for i in range(5):
  for j in range(5):
   a,b=S[i],S[j]
   if i==j:G[i][j]=phi(a)
   elif a&b==0:G[i][j]=psi(a,b)
   elif a&b==a:G[i][j]=psi(a,65535^b)
   elif a&b==b:G[i][j]=psi(b,65535^a)
   else:raise AssertionError('nonlaminar')
 return sum(G[i][j]*w[i]*w[j] for i in range(5) for j in range(5))
random.seed(7182)
for t in range(1000):
 lab=[random.randrange(6) for _ in range(16)]
 for z in range(6):lab[z]=z
 random.shuffle(lab)
 atoms=[sum(1<<i for i,z in enumerate(lab) if z==k) for k in range(6)]
 w=[Fraction(random.randrange(7),random.randrange(1,5)) for _ in range(5)]
 assert direct(atoms,w)==gramq(atoms,w)
print('Independent direct distance == split Gram on 1000 rational cases: PASS')
