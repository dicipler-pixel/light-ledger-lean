import numpy as np, random
from scipy.optimize import minimize
from qp import rz_float

def kern(m,s,t):
    if m==5:
        return [s,t,1-2*s-2*t,t,s]
    if m==6:
        u=0.5-s-t
        return [s,t,u,u,t,s]

def abf(vals,m,L,R):
    # vals = [(s,t,lam)...] lam of last is 1-sum
    comps=[]; tot=0.0
    for i in range(R-1):
        s,t,lam=vals[3*i],vals[3*i+1],vals[3*i+2]
        comps.append((lam,kern(m,s,t))); tot+=lam
    comps.append((1-tot,kern(m,vals[3*(R-1)],vals[3*(R-1)+1])))
    if any(w<=0 for w,p in comps):
        return 5.0
    if any(min(p)<-1e-12 for w,p in comps): return 5.0
    N=L*m
    Rz,_=rz_float(comps,m,L)
    P=sum(w*sum(x*x for x in p) for w,p in comps)
    return P*(m-2*Rz)

def randstart(m,R):
    while True:
        pts=[]
        for i in range(R):
            a=random.random(); b=random.random()
            if a+b>1: a,b=1-a,1-b
            pts.append((0.5*a,0.5*b))
        lams=[random.random() for _ in range(R-1)]
        lams=[l*0.8 for l in lams]
        if sum(lams)<0.95: break
    v=[]
    for i in range(R-1):
        v+= [pts[i][0],pts[i][1],lams[i]]
    v+=[pts[R-1][0],pts[R-1][1]]
    return np.array(v)

for m in (5,6):
    for L in (1,2,3,4):
        for R in ((1,2) if m==5 else (1,2,3)):
            best=(5,None)
            for trial in range(120):
                x0=randstart(m,max(R,2))
                if R==1:
                    x0=x0[:2]
                    f=lambda v: abf([v[0],v[1],1.0],m,L,2)
                else:
                    f=lambda v: abf(list(v),m,L,R)
                try:
                    res=minimize(f,x0,method='Nelder-Mead',options={'maxiter':800,'xatol':1e-9,'fatol':1e-12})
                except Exception as e:
                    continue
                if res.fun<best[0]: best=(res.fun,res.x.copy())
            print("m=%d L=%d R=%d best ab=%.7f"%(m,L,R,best[0]))
            print("     x=",np.round(best[1],6) if best[1] is not None else None,flush=True)
