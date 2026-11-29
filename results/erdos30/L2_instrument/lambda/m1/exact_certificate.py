#!/usr/bin/env python3
"""Independent exact primal/dual certificate for a paired-integer-root Poisson LP."""
import json,sys,time
from fractions import Fraction as F

def fall(n,j):
 z=1
 for i in range(j):z*=n-i
 return z

def paired_polynomial(pairs):
 # P=(1-x) prod_a(1-x/a)(1-x/(a+1)); coefficients in falling-factorial basis.
 c=[F(1)]
 for r in [1]+[r for a in pairs for r in (a,a+1)]:
  d=[F(0)]*(len(c)+1)
  for j,cj in enumerate(c):
   d[j]+=cj*(1-F(j,r));d[j+1]-=cj/r
  c=d
 return c

def solve(A,b,log=True):
 A=[row[:] for row in A];b=b[:];n=len(b)
 for k in range(n):
  p=next(i for i in range(k,n) if A[i][k])
  if p!=k:A[k],A[p]=A[p],A[k];b[k],b[p]=b[p],b[k]
  pv=A[k][k]
  for i in range(k+1,n):
   if not A[i][k]:continue
   f=A[i][k]/pv;A[i][k]=F(0)
   for j in range(k+1,n):A[i][j]-=f*A[k][j]
   b[i]-=f*b[k]
  if log and (k%10==0 or k+1==n):print('elimination',k+1,'/',n,flush=True)
 y=[F(0)]*n
 for i in range(n-1,-1,-1):y[i]=(b[i]-sum(A[i][j]*y[j] for j in range(i+1,n)))/A[i][i]
 return y

def main(t):
 d=json.load(open(f'optimized_pairs_{t}.json'));pairs=d['pairs'];R=[1]+[r for a in pairs for r in (a,a+1)]
 m=2*t+1;assert len(R)==m
 st=time.time();c=paired_polynomial(pairs);v=sum(c[j]*t**j for j in range(m+1))
 print('primal value',v,'float',float(v),'eff',float(v)*__import__('math').exp(t),'seconds',time.time()-st,flush=True)
 # Sign is elementary: 1-n<=0 and each consecutive-pair factor is nonnegative on integers.
 A=[[F(fall(r,j)) for r in R] for j in range(1,m+1)]
 b=[F(t)**j for j in range(1,m+1)]
 y=solve(A,b)
 print('minimum weight',min(y),'positive',all(z>0 for z in y),'seconds',time.time()-st,flush=True)
 # Independent full replay of every equation.
 for j in range(1,m+1):
  assert sum((y[i]*fall(R[i],j) for i in range(m)),F(0))==F(t)**j
 mass=sum(y,F(0));assert mass+v==1
 out={'t':t,'degree':m,'roots':R,'pairs':pairs,'primal_value':str(v),'dual_mass':str(mass),
      'weights':[str(z) for z in y],'all_weights_strictly_positive':all(z>0 for z in y),
      'all_moment_equations_exact':True,'mass_plus_value_equals_one':True,
      'seconds':time.time()-st}
 json.dump(out,open(f'certificate_t{t}.json','w'),indent=1)
 print('mass',mass,'value+mass',mass+v,'elapsed',time.time()-st,flush=True)
if __name__=='__main__':main(int(sys.argv[1]))
