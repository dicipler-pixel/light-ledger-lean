import numpy as np, time, sys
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
    P=P_of(m,ms,mt,cov)
    return P*(m-2*D)

def obj(x,m,L,n):
    pts=[(x[2*k],x[2*k+1]) for k in range(n)]
    e=np.exp(x[2*n:]-np.max(x[2*n:])); w=e/e.sum()
    pen=0.0
    for (a,b) in pts: pen+=max(0,-a)+max(0,-b)+max(0,a+b-0.5)
    if pen>0: return 5.0+10*pen
    return F_atoms(m,L,pts,list(w))

def run(m,L,n,nsamp,ntop,seed,ntop_ref=None):
    rng=np.random.default_rng(seed); t0=time.time()
    best=(9,None,None)
    nc=0
    cands=[]
    for i in range(nsamp):
        pts=[]
        for k in range(n):
            a=rng.uniform(0,0.5); b=rng.uniform(0,0.5-a); pts.append((a,b))
        w=list(rng.dirichlet(np.ones(n)))
        f=F_atoms(m,L,pts,w)
        if f<best[0]: best=(f,pts,w)
        cands.append((f,i))
    cands.sort(); 
    print(f"m={m} L={L} R={n}: random({nsamp}) best={best[0]:.8f} ({time.time()-t0:.1f}s)")
    # refine top
    idxs=[i for _,i in cands[:ntop]]
    rng2=np.random.default_rng(seed+100)
    for i in idxs:
        pass
    # regenerate top points (store separately)
    return best

def run2(m,L,n,nsamp,ntop,seed):
    rng=np.random.default_rng(seed); t0=time.time()
    pts_list=[]; w_list=[]; fs=[]
    for i in range(nsamp):
        pts=[]
        for k in range(n):
            a=rng.uniform(0,0.5); b=rng.uniform(0,0.5-a); pts.append((a,b))
        w=list(rng.dirichlet(np.ones(n)))
        f=F_atoms(m,L,pts,w); fs.append(f); pts_list.append(pts); w_list.append(w)
    order=np.argsort(fs)
    print(f"m={m} L={L} R={n}: random({nsamp}) best={fs[order[0]]:.8f} ({time.time()-t0:.1f}s)")
    best=(fs[order[0]],pts_list[order[0]],w_list[order[0]])
    for i in order[:ntop]:
        pts=pts_list[i]; w=w_list[i]
        x0=np.array([c for a in pts for c in a]+[np.log(w[k]/w[-1]) for k in range(n-1)])
        r=minimize(lambda x: obj(x,m,L,n),x0,method='Nelder-Mead',
                   options={'maxiter':4000,'maxfev':4000,'xatol':1e-13,'fatol':1e-15})
        if r.fun<best[0]:
            e=np.exp(r.x[2*n:]-np.max(r.x[2*n:])); ww=e/e.sum()
            best=(r.fun,[(r.x[2*k],r.x[2*k+1]) for k in range(n)],list(ww))
    f=best[0]
    print(f"   REFINED F={f:.10f}   atoms={[(round(a,7),round(b,7)) for a,b in best[1]]} w={[round(float(x),7) for x in best[2]]}  ({time.time()-t0:.0f}s)")
    return best,f

if __name__=="__main__":
    m=int(sys.argv[1]); L=int(sys.argv[2]); n=int(sys.argv[3]); ns=int(sys.argv[4]); ntop=int(sys.argv[5]); seed=int(sys.argv[6])
    run2(m,L,n,ns,ntop,seed)
