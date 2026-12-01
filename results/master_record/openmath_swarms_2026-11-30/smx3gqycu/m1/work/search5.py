import numpy as np, time
from scipy.optimize import minimize
from mm import *

def F_atoms(m,L,atoms,wts):
    ms=float(sum(w*a[0] for w,a in zip(wts,atoms))); mt=float(sum(w*a[1] for w,a in zip(wts,atoms)))
    css=cst=ctt=0.0
    for w,a in zip(wts,atoms):
        ds=a[0]-ms; dt=a[1]-mt
        css+=w*ds*ds; cst+=w*ds*dt; ctt+=w*dt*dt
    cov=[[css,cst],[cst,ctt]]
    D,_=D_moment(m,L,ms,mt,cov)
    return P_of(m,ms,mt,cov)*(m-2*D), D, P_of(m,ms,mt,cov)

def obj5(x,m,L,natoms):
    pts=[(x[2*k],x[2*k+1]) for k in range(natoms)]
    e=np.exp(x[2*natoms:]-np.max(x[2*natoms:])); w=e/e.sum()
    for (a,b) in pts:
        if a<0 or b<0 or a+b>0.5: return 5.0+10*(max(0,-a)+max(0,-b)+max(0,a+b-0.5))
    f,_,_=F_atoms(m,L,pts,list(w)); return f

def run(m,L,natoms=2,nsamp=20000,ntop=40,seed=1):
    rng=np.random.default_rng(seed); t0=time.time(); cands=[]
    for i in range(nsamp):
        pts=[(rng.uniform(0,0.5),0) for _ in range(natoms)]
        pts=[(a,rng.uniform(0,0.5-a)) for a,_ in pts]
        w=list(rng.dirichlet(np.ones(natoms)))
        f,_,_=F_atoms(m,L,pts,w); cands.append((f,pts,w))
    cands.sort(key=lambda z:z[0])
    print(f"m={m} L={L} R={natoms}: random best={cands[0][0]:.6f}  ({time.time()-t0:.1f}s)")
    best=cands[0]
    for f0,pts,w in cands[:ntop]:
        x0=np.array([c for a in pts for c in a]+[np.log(w[k]/w[-1]) for k in range(natoms-1)])
        r=minimize(lambda x: obj5(x,m,L,natoms),x0,method='Nelder-Mead',
                   options={'maxiter':3000,'maxfev':3000,'xatol':1e-12,'fatol':1e-14})
        if r.fun<best[0]:
            e=np.exp(r.x[2*natoms:]-np.max(r.x[2*natoms:])); ww=e/e.sum()
            best=(r.fun,[(r.x[2*k],r.x[2*k+1]) for k in range(natoms)],list(ww))
    f,D,P=F_atoms(m,L,best[1],best[2])
    print(f"   refined best F={f:.10f}  a={m*P:.8f} b={1-2*D/m:.8f} D={D:.8f} P={P:.8f}")
    print(f"   atoms={[(round(a,8),round(b,8)) for a,b in best[1]]} w={[round(x,8) for x in best[2]]}")
    ms=sum(w*a[0] for w,a in zip(best[2],best[1])); mt=sum(w*a[1] for w,a in zip(best[2],best[1]))
    print(f"   mean kernel=(s,t)=({ms:.8f},{mt:.8f}) u={1-2*ms-2*mt:.8f}  total time {time.time()-t0:.0f}s")
    return best

for L in [3,8]:
    run(5,L,2,nsamp=20000,ntop=40,seed=L)
