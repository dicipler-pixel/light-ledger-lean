import numpy as np, sys, time
from scipy.optimize import minimize
from floor import S_fast
from kernels import nfree, kernel_from_x

def make_mix(m,x,R):
    nf=nfree(m); logits=np.concatenate([[0.0],x[R*nf:R*nf+R-1]])
    lam=np.exp(logits-logits.max()); lam=lam/lam.sum()
    return [(float(lam[r]), kernel_from_x(m, x[r*nf:(r+1)*nf])) for r in range(R)]

def ab_mix(m,L,mix):
    S,mu=S_fast(m,L,mix)
    P=sum(l*float(np.dot(p,p)) for l,p in mix)
    return P*(m+2*S-2*L*m), S, P

def f(m,L,x,R):
    v,S,P=ab_mix(m,L,make_mix(m,x,R)); return v if np.isfinite(v) else 1e3

def extend(m1, m2, x, R):
    """embed mixture params from width m1 to m2 (m2>=m1), same parity, pad edges with small values"""
    nf1=nfree(m1); nf2=nfree(m2); d=nf2-nf1; out=[]
    for r in range(R):
        fr = x[r*nf1:(r+1)*nf1]
        new = np.concatenate([fr, np.full(d, 1e-4)])
        out.append(new)
    return np.concatenate(out+[x[R*nf1:R*nf1+R-1]])

def refine(m,L,R,x0,secs=60,seed=0):
    rng=np.random.default_rng(seed); t0=time.time(); best=(f(m,L,x0,R),x0.copy()); cur=x0.copy()
    while time.time()-t0<secs:
        r=minimize(lambda x: f(m,L,x,R), cur, method='Powell',
                   options=dict(maxiter=4000,xtol=1e-11,ftol=1e-14,maxfev=40000))
        if r.fun<best[0]: best=(r.fun,r.x.copy())
        if best[0]<0.8888: break
        cur = best[1] + rng.normal(0,0.02,len(x0))
    return best

if __name__=="__main__":
    # m=7 best (L=3,R=3) from earlier run
    x7 = np.array([0.0,0.119,0.21, 0.124,0.19,0.186, 0.092,0.123,0.148, 0.0,0.0])
    # that x7 was nf=3,R=3 => 9 + 2 = 11 entries ; adjust
    x7 = np.array([0.0,0.119,0.21, 0.124,0.19,0.186, 0.092,0.123,0.148, 0.5,0.5])
    v,x=refine(7,3,3,x7,secs=20); print("m=7 L=3 R=3 refined:",round(v,7),flush=True)
    for m in [9]:
        R=m//2
        x0 = extend(7,m,x,3) if R==3 else None
        if R>3:
            rng=np.random.default_rng(5); nf=nfree(m)
            base=[]
            for r in range(3): base.append(x[r*nf:(r+1)*nf] if len(x)>=3*nf+2 else np.zeros(nf))
            newk = np.concatenate([np.full(nf,np.mean(base)), ])
            x0 = np.concatenate(list(base)+[newk, x[-2:].tolist()++[0.0] if False else x[-2:].tolist()+[0.0]])
        vv,xx=refine(m,3,R,x0,secs=90,seed=1)
        print(f"m={m} L=3 R={R}: {round(vv,7)}",flush=True)
        np.save(f"best_{m}_3_{R}.npy",xx)
