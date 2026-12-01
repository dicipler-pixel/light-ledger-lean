import numpy as np, random, sys, json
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
random.seed(99)
m=int(sys.argv[1]); L=int(sys.argv[2]); R=int(sys.argv[3])
best=(5,None)
starts=[]
# structured starts: dominant near-uniform + concentrated middle, various widths
for s1 in (0.14,0.16,0.18,0.2):
    for t1 in (0.18,0.2,0.22):
        for lam in (0.85,0.9,0.95):
            for s2 in (0.0,0.01,0.05):
                for t2 in (0.05,0.1,0.15):
                    starts.append(np.array([s1,t1,lam,s2,t2]))
for _ in range(60):
    a=random.random(); b=random.random()
    if a+b>1: a,b=1-a,1-b
    starts.append(np.array([0.16+0.1*(random.random()-0.5),0.21+0.1*(random.random()-0.5),0.7+0.3*random.random(),0.5*random.random()*0.3,0.5*random.random()*0.4]))
for x0 in starts:
    f=lambda v: abf(list(v),m,L,R)
    res=minimize(f,x0,method='Nelder-Mead',options={'maxiter':4000,'maxfev':8000,'xatol':1e-12,'fatol':1e-15})
    x=np.round(res.x,12)
    res2=minimize(f,x,method='Nelder-Mead',options={'maxiter':4000,'maxfev':8000,'xatol':1e-12,'fatol':1e-15})
    if res2.fun<best[0]: best=(res2.fun,res2.x.copy())
print("m=%d L=%d R=%d best=%.10f"%(m,L,R,best[0]))
print("x=",list(np.round(best[1],9)))
# report composition and diagnostic
x=list(best[1]); comps=[]
for i in range(R-1): comps.append((x[3*i+2],kern(m,x[3*i],x[3*i+1])))
comps.append((1-sum(x[3*i+2] for i in range(R-1)),kern(m,x[3*(R-1)],x[3*(R-1)+1])))
Rz,sol=rz_float(comps,m,L)
N=L*m
print("comps=",[(round(w,9),[round(v,9) for v in p]) for w,p in comps])
print("Rz=%.10f  S=N-Rz=%.10f  P=%.10f"%(Rz,N-Rz,sum(w*sum(v*v for v in p) for w,p in comps)))
print("y=",[round(v,8) for v in sol])
print("support=",[i for i,v in enumerate(sol) if v>1e-9])
