import numpy as np, sys, time
from scipy.optimize import minimize
from floor import S_fast
from kernels import nfree

def smax(v):
    e=np.exp(v-v.max()); return e/e.sum()

def unpack(m,y,R):
    nf=nfree(m)
    mix=[]
    for r in range(R):
        yy = y[r*(nf+1):(r+1)*(nf+1)]
        e = np.exp(yy-yy.max()); w = e/(1.0+e.sum())
        free = 0.5*w[:nf] if nf>0 else np.array([])
        mid = 1.0-2.0*free.sum()
        if m%2: p=np.concatenate([free,[mid],free[::-1]])
        else:   p=np.concatenate([free,[mid/2,mid/2],free[::-1]])
        mix.append((0.0,p))
    lam = smax(np.concatenate([[0.0], y[R*(nf+1):]]))
    return [(float(lam[r]), mix[r][1]) for r in range(R)]

def ab_mix(m,L,mix):
    S,mu=S_fast(m,L,mix)
    P=sum(l*float(np.dot(p,p)) for l,p in mix)
    return P*(m+2*S-2*L*m), S, P

def obj(m,L,y,R):
    v,S,P=ab_mix(m,L,unpack(m,y,R))
    return v if np.isfinite(v) else 1e3

def run(m,L,R,secs=30,seed=0,nstart=99):
    rng=np.random.default_rng(seed); nf=nfree(m); t0=time.time(); best=(1e9,None); k=0
    dim=R*(nf+1)+R-1
    while time.time()-t0<secs and k<nstart:
        k+=1
        y0=np.concatenate([rng.normal(0,1.2,R*(nf+1)), rng.normal(0,1.0,R-1)])
        r=minimize(lambda y: obj(m,L,y,R), y0, method='L-BFGS-B',
                   options=dict(maxiter=800, maxfun=200000, ftol=1e-15, gtol=1e-12))
        # polish with powell
        r2=minimize(lambda y: obj(m,L,y,R), r.x, method='Powell',
                   options=dict(maxiter=2000,xtol=1e-10,ftol=1e-13,maxfev=30000))
        v=min(r.fun,r2.fun); x = r.x if r.fun<r2.fun else r2.x
        if v<best[0]: best=(v,x.copy())
        if best[0]<0.888889: break
    return best[0],best[1],k,dim

for arg in sys.argv[1:]:
    m,L,R=map(int,arg.split(','))
    v,y,k,dim=run(m,L,R,secs=float(25))
    mix=unpack(m,y,R)
    print(f"m={m} L={L} R={R} dim={dim}: min ab={v:.6f} ({k} starts)", [(round(float(l),3),[round(float(q),3) for q in p]) for l,p in mix], flush=True)
