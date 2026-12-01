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
    if any(w<=1e-9 for w,p in comps) or any(min(p)<-1e-12 for w,p in comps): return 5.0
    Rz,_=rz_float(comps,m,L)
    P=sum(w*sum(x*x for x in p) for w,p in comps)
    return P*(m-2*Rz)
def randstart(m,R):
    v=[]
    for i in range(R-1):
        a=random.random(); b=random.random()
        if a+b>1: a,b=1-a,1-b
        v+=[0.5*a,0.5*b,random.random()*0.9/R]
    a=random.random(); b=random.random()
    if a+b>1: a,b=1-a,1-b
    return np.array(v+[0.5*a,0.5*b])
m=int(sys.argv[1]); L=int(sys.argv[2]); R=int(sys.argv[3]); nt=int(sys.argv[4]); seed=int(sys.argv[5])
random.seed(seed)
best=(5,None)
for trial in range(nt):
    x0=randstart(m,R)
    if trial%4==1:  # diagonal-ish start
        x0=np.array([x0[0],x0[0]]+list(x0[2:]))
        x0[-2]=x0[-1] if len(x0)>2 else x0[-2]
    f=lambda v: abf(list(v),m,L,R)
    res=minimize(f,x0,method='Nelder-Mead',options={'maxiter':2000,'maxfev':4000,'xatol':1e-11,'fatol':1e-14})
    if res.fun<best[0]: best=(res.fun,res.x.copy())
print("m=%d L=%d R=%d nt=%d  ab=%.8f  x=%s"%(m,L,R,nt,best[0],np.round(best[1],6).tolist()))
