import numpy as np, sys, time, json
from scipy.optimize import minimize
from floor import S_fast
from kernels import nfree, kernel_from_x
from search import make_mix, ab_mix, f

def refine(m,L,R,x0,secs=40,seed=0,target=0.8888):
    rng=np.random.default_rng(seed); t0=time.time(); nf=nfree(m)
    best=(f(m,L,x0,R),x0.copy()); cur=x0.copy()
    while time.time()-t0<secs:
        r=minimize(lambda x: f(m,L,x,R), cur, method='Powell',
                   options=dict(maxiter=5000,xtol=1e-11,ftol=1e-14,maxfev=50000))
        if r.fun<best[0]: best=(r.fun,r.x.copy())
        if best[0]<target: break
        cur = best[1]+rng.normal(0,0.03,len(x0))
    return best

def randstart(m,R,rng):
    nf=nfree(m)
    return np.concatenate([rng.dirichlet(np.ones(nf+1)*1.3)[:nf]*0.5 for _ in range(R)]+[rng.normal(0,0.8,R-1)])

if __name__=="__main__":
    res={}
    jobs=[(6,3,3,45),(6,4,3,45),(8,3,4,60),(8,2,4,35)]
    for (m,L,R,secs) in jobs:
        rng=np.random.default_rng(m*100+L)
        t0=time.time(); bestv=1e9; bestx=None
        while time.time()-t0<secs:
            x0=randstart(m,R,rng)
            v,x=refine(m,L,R,x0,secs=min(secs,25),seed=int(rng.integers(1e6)),target=0.8888)
            if v<bestv: bestv=v; bestx=x.copy()
            if bestv<0.8888: break
        res[f"{m},{L},{R}"]=(bestv,bestx.tolist())
        print(f"m={m} L={L} R={R}: best ab = {bestv:.8f}",flush=True)
        json.dump(res,open("hunt_results.json","w"))
