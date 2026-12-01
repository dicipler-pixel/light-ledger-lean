import numpy as np, sys, time
from scipy.optimize import minimize
from floor import S_fast
from kernels import nfree, kernel_from_x

def make_mix(m,x,R):
    nf=nfree(m); logits=np.concatenate([[0.0],x[R*nf:R*nf+R-1]])
    lam=np.exp(logits-logits.max()); lam=np.maximum(lam/lam.sum(),1e-9); lam=lam/lam.sum()
    return [(float(lam[r]), kernel_from_x(m, x[r*nf:(r+1)*nf])) for r in range(R)]

def ab_mix(m,L,mix):
    S,mu=S_fast(m,L,mix)
    P=sum(l*float(np.dot(p,p)) for l,p in mix)
    return P*(m+2*S-2*L*m), S, P

def f(m,L,x,R): 
    v,S,P=ab_mix(m,L,make_mix(m,x,R))
    return v if np.isfinite(v) else 1e3

def search(m,L,R,secs=40,seed=1):
    rng=np.random.default_rng(seed); nf=nfree(m); t0=time.time()
    bestv=1e9; bestx=None; k=0
    while time.time()-t0 < secs:
        k+=1
        x0=np.concatenate([ (rng.dirichlet(np.ones(nf+1)*1.3)[:nf]*0.5) for _ in range(R)] + [rng.normal(0,1.0,R-1)])
        r=minimize(lambda x: f(m,L,x,R), x0, method='Powell', options=dict(maxiter=3000,xtol=2e-9,ftol=1e-11,maxfev=15000))
        if r.fun<bestv: bestv=r.fun; bestx=r.x.copy()
        if bestv<0.9: break
    return bestv,bestx,k

if __name__=="__main__":
    jobs=[]
    for arg in sys.argv[1:]:
        m,L,R=map(int,arg.split(','))
        jobs.append((m,L,R))
    for (m,L,R) in jobs:
        v,x,k=search(m,L,R,secs=25)
        mix=make_mix(m,x,R)
        print(f"m={m} L={L} R={R}: min ab={v:.6f} ({k} starts)", [(round(float(l),3),[round(float(q),3) for q in p]) for l,p in mix], flush=True)
