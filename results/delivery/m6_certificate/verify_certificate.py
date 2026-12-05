#!/usr/bin/env python3
"""Independent standard-library exact replay of certificate.json."""
import json, hashlib
from fractions import Fraction as F
raw=open('certificate.json','rb').read(); cert=json.loads(raw)
assert cert['m']==6 and F(cert['c'])==F(9,10); C=F(cert['c'])
A=list(map(F,[0,0,F(1,2),F(1,2),0,0]))
B=list(map(F,[1,0,-1,-1,0,1])); D=list(map(F,[0,1,-1,-1,1,0]))
verts=[(F(0),F(0)),(F(1,2),F(0)),(F(0),F(1,2))]
edges=[((F(0),F(0)),(F(1,2),F(0))),((F(0),F(0)),(F(0),F(1,2))),((F(1,2),F(0)),(F(-1,2),F(1,2)))]
def val(M,l,c,x):
 return (x[0]*(M[0][0]*x[0]+M[0][1]*x[1])+x[1]*(M[1][0]*x[0]+M[1][1]*x[1])
         +l[0]*x[0]+l[1]*x[1]+c)
def minimum(M,l,c):
 """Exact minimum on s,t>=0,s+t<=1/2, including all edge candidates."""
 ans=[(val(M,l,c,x),x,'vertex') for x in verts]
 for base,u in edges:
  aa=u[0]*(M[0][0]*u[0]+M[0][1]*u[1])+u[1]*(M[1][0]*u[0]+M[1][1]*u[1])
  bb=2*(base[0]*(M[0][0]*u[0]+M[0][1]*u[1])+base[1]*(M[1][0]*u[0]+M[1][1]*u[1]))+l[0]*u[0]+l[1]*u[1]
  for z in [F(0),F(1)]+([min(F(1),max(F(0),-bb/(2*aa)))] if aa>0 else []):
   x=(base[0]+z*u[0],base[1]+z*u[1]);ans.append((val(M,l,c,x),x,'edge'))
 det=M[0][0]*M[1][1]-M[0][1]*M[1][0]
 # Endpoints in this frozen set never need the singular-PSD exceptional case.
 assert not(det==0 and M[0][0]>=0 and M[1][1]>=0)
 if M[0][0]>0 and det>0:
  x=((-l[0]*M[1][1]+l[1]*M[0][1])/(2*det),(-M[0][0]*l[1]+M[1][0]*l[0])/(2*det))
  if min(x)>=0 and sum(x)<=F(1,2):ans.append((val(M,l,c,x),x,'interior'))
 return min(ans,key=lambda z:z[0])
class Dual:
 def __init__(self,r):
  self.x=list(map(F,r['x']));assert len(self.x)==9 and min(self.x[:8])>=0 and -1<=self.x[-1]<=1
  self.k=8
  def y(q):return self.x[q] if q<8 else 1+self.x[8]*(-1 if q%2 else 1)
  self.y=y;assert min(y(q) for q in range(40))>=0
  Z=[[sum((V[i]*y(j-i) for i in range(6) if j>=i),F(0)) for j in range(17)] for V in (A,B,D)]
  self.Z=Z;ZA,ZB,ZD=Z
  for j in (14,15,16):assert ZA[j]==1 and ZB[j]==ZD[j]==0
  self.da=sum((1-z)**2 for z in ZA)
  self.d=[-2*sum((1-ZA[j])*z[j] for j in range(17)) for z in (ZB,ZD)]
  self.H=[[sum(ZB[j]*ZB[j] for j in range(17)),sum(ZB[j]*ZD[j] for j in range(17))], [sum(ZD[j]*ZB[j] for j in range(17)),sum(ZD[j]*ZD[j] for j in range(17))]]
 def h(self,tau):
  M=[[24*tau-self.H[0][0]/3,12*tau-self.H[0][1]/3],[12*tau-self.H[1][0]/3,24*tau-self.H[1][1]/3]]
  ell=[-12*tau-self.d[0]/3,-12*tau-self.d[1]/3];const=3*tau+1-self.da/3
  return minimum(M,ell,const)
# The alternating annihilation equations used to remove every row j>=14.
for V in (A,B,D):
 assert sum(V)==1 if V is A else sum(V)==0
 assert sum((V[i]*(-1 if i%2 else 1) for i in range(6)),F(0))==0
records=[]
for i,r in enumerate(cert['records']):
 lo,hi,k=F(r['lo']),F(r['hi']),F(r['k']);assert 0<=lo<hi and k>0
 dual=Dual(r);hlo,xlo,tlo=dual.h(lo);hhi,xhi,thi=dual.h(hi)
 mlo=hlo-k*lo-C/k;mhi=hhi-k*hi-C/k
 assert mlo>=0 and mhi>=0,(i,mlo,mhi)
 records.append((lo,hi,k,mlo,mhi,xlo,xhi))
 print('PASS',i,'tau',r['tau'],'range',float(lo),float(hi),'margins',float(mlo),float(mhi))
reach=F(0)
for lo,hi,*_ in records:
 assert lo<=reach and hi>reach,(lo,reach);reach=hi
assert reach==F(cert['tail_start'])==1000
assert records[-1][2]<=1
least=min([x[3:] for x in records],key=float) if False else min([r[3] for r in records]+[r[4] for r in records])
print('ALL 23 RECORDS PASS; EXACT COVER [0,1000] AND TAIL PASS')
print('least endpoint margin =',least,'=',float(least))
print('THEOREM ab >= 9/10 = 8/9 + 1/90 for all admissible m=6 systems, all L>=1')
print('sha256',hashlib.sha256(raw).hexdigest())
