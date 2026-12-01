import numpy as np, random, sys
from scipy.optimize import minimize
from qp import rz_float

def kern(m,s,t):
    if m==5: return [s,t,1-2*s-2*t,t,s]
    u=0.5-s-t; return [s,t,u,u,t,s]

def abf(vals,m,L,R):
    comps=[]; tot=0.0
    for i in range(R-1):
        s,t,lam=vals[3*i],vals[3*i+1],vals[3*i+2]
        comps.append((lam,kern(m,s,t))); tot+=lam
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
    v+=[0.5*a,0.5*b]
    return np.array(v)

m=int(sys.argv[1]); Ls=[int(x) for x in sys.argv[2].split(',')]; Rs=[int(x) for x in sys.argv[3].split(',')]
nt=int(sys.argv[4])
random.seed(7)
for L in Ls:
    for R in Rs:
        best=(5,None)
        for trial in range(nt):
            x0=randstart(m,R)
            f=lambda v: abf(list(v),m,L,R)
            res=minimize(f,x0,method='Nelder-Mead',options={'maxiter':1500,'maxfev':3000,'xatol':1e-10,'fatol':1e-13})
            if res.fun<best[0]: best=(res.fun,res.x.copy())
        print("m=%d L=%d R=%d  ab=%.8f  x=%s"%(m,L,R,best[0],np.round(best[1],5).tolist()),flush=True)
