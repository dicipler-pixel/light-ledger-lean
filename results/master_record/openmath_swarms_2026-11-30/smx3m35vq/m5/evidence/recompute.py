"""Recompute the B_table_audit numbers from the live OEIS b-file (CC BY 4.0, oeis.org/A143824)."""
import math, sys
from collections import Counter
h={}
for line in open(sys.argv[1]):
    line=line.strip()
    if not line or line.startswith('('): continue
    n,v=line.split(); h[int(n)]=int(v)
N=586
D={n: h[n]-math.isqrt(n) for n in range(1,N+1)}
print("D=h-isqrt(N) distribution over 1..586:", dict(sorted(Counter(D.values()).items())))
rec=[];best=-1
for n in range(1,N+1):
    if D[n]>best: rec.append((n,D[n],h[n])); best=D[n]
print("D strict records (N,D,h):", rec)
def Egt(n,m):
    a=h[n]-h[m]
    if a<0: return False
    c=n-m-a*a
    return True if c<=0 else 4*a*a*m>c*c
rec2=[];bestm=None
for n in range(1,N+1):
    if bestm is None or Egt(n,bestm): rec2.append(n); bestm=n
print("strict record sites of E=h-sqrt(N):", len(rec2), rec2)
print("h(493)=%d  E(493)=%.6f   h(586)=%d E(586)=%.6f" % (h[493], h[493]-math.sqrt(493), h[586], h[586]-math.sqrt(586)))
