import numpy as np, sys
from scipy.optimize import minimize
from floor import S_fast
from kernels import nfree, kernel_from_x

def make_mix(m, x, R):
    nf=nfree(m); mix=[]
    logits = np.concatenate([[0.0], x[R*nf:R*nf+R-1]])
    lam = np.exp(logits - logits.max()); lam = lam/lam.sum()
    for r in range(R):
        mix.append((float(lam[r]), kernel_from_x(m, x[r*nf:(r+1)*nf])))
    return mix

def ab_mix(m,L,mix):
    S,mu = S_fast(m,L,mix)
    P = sum(lam*float(np.dot(p,p)) for lam,p in mix)
    N = L*m
    return P*(m+2*S-2*N), S, P

def ab_param(m,L,x,R):
    v,S,P = ab_mix(m,L,make_mix(m,x,R))
    return v if np.isfinite(v) else 1e3

def best(m,L,R,starts=200,seed=0):
    rng=np.random.default_rng(seed); bestv=1e9; bestx=None; nf=nfree(m)
    for k in range(starts):
        x0=np.concatenate([rng.uniform(0,0.5/max(1,2*nf),R*nf), rng.normal(0,1.2,R-1)]) if nf>0 else rng.normal(0,1.2,R-1)
        r=minimize(lambda x: ab_param(m,L,x,R), x0, method='Powell',
                   options=dict(maxiter=4000,xtol=1e-9,ftol=1e-12,maxfev=20000))
        if r.fun<bestv: bestv=r.fun; bestx=r.x.copy()
    return bestv,bestx

if __name__=="__main__":
    which=[int(a) for a in sys.argv[1:]] or [4]
    for m in which:
        for L in [1,2,3]:
            for R in ([1,2] if m==5 else [1,2,3]):
                v,x=best(m,L,R,starts=(150 if R>1 else 60))
                mix=make_mix(m,x,R)
                print(f"m={m} L={L} R={R} min ab={v:.9f}", [(round(float(l),4),[round(float(q),4) for q in p]) for l,p in mix], flush=True)
