import numpy as np, random, sys
from scipy.optimize import minimize
from qp import rz_float
def kern(m,s,t):
    if m==5: return [s,t,1-2*s-2*t,t,s]
    u=0.5-s-t; return [s,t,u,u,t,s]
def abf(vals,m,L,R):
    comps=[]; tot=0.0
    for i in range(R-1):
        comps.append((vals[3*i+2],kern(m,vals[3*i],vals[3*i+1]))); tot+=vals[3*i+2]
    comps.append((1-tot,kern(m,vals[3*(R-1)],vals[3*(R-1)+1])))
    if any(w<=1e-12 for w,p in comps) or any(min(p)<-1e-12 for w,p in comps): return 5.0
    Rz,_=rz_float(comps,m,L)
    P=sum(w*sum(x*x for x in p) for w,p in comps)
    return P*(m-2*Rz)
m=int(sys.argv[1]); L=int(sys.argv[2]); R=int(sys.argv[3])
x0=np.array([float(v) for v in sys.argv[4].split(',')])
f=lambda v: abf(list(v),m,L,R)
res=minimize(f,x0,method='Nelder-Mead',options={'maxiter':3000,'maxfev':6000,'xatol':1e-13,'fatol':1e-16})
x=list(res.x)
print("ab=%.12f"%res.fun)
print("x=",[round(v,10) for v in x])
comps=[]
for i in range(R-1): comps.append((x[3*i+2],kern(m,x[3*i],x[3*i+1])))
comps.append((1-sum(x[3*i+2] for i in range(R-1)),kern(m,x[3*(R-1)],x[3*(R-1)+1])))
Rz,sol=rz_float(comps,m,L)
print("comps=",[(round(w,10),[round(v,10) for v in p]) for w,p in comps])
print("Rz=%.12f  P=%.12f"%(Rz,sum(w*sum(v*v for v in p) for w,p in comps)))
print("support=",[i for i,v in enumerate(sol) if v>1e-10])
print("y on supp=",[(i,round(sol[i],8)) for i in range(len(sol)) if sol[i]>1e-10])
