import numpy as np, itertools
from scipy.optimize import minimize
from fast import Dfast

def build_mix(x, m, R):
    """x = [kernel free params (h each) * R, logit lam ...]; returns kernels, lam"""
    h=m//2
    ks=[]
    for r in range(R):
        pars=[max(0.0,v) for v in x[r*h:(r+1)*h]]
        s=sum(pars)
        if m%2==0:
            if s<=0: pars=[1.0/h]*h; s=1.0
            pars=[v/s*0.5 for v in pars]
            p=list(pars)+list(pars[::-1])
        else:
            if s>0.5: pars=[v*0.5/s for v in pars]
            p=list(pars)+[1-2*sum(pars)]+list(pars[::-1])
        ks.append([max(0.0,v) for v in p])
    w=np.exp(np.array(x[R*h:R*h+R-1]))
    lam=list(w/(1+w.sum()))+[1/(1+w.sum())]
    return ks,lam

def ab_mix(x,m,L,R):
    ks,lam=build_mix(x,m,R)
    D=Dfast(ks,lam,L)
    P=sum(lam[r]*sum(v*v for v in ks[r]) for r in range(R))
    return P*(m-2*D), D, P, ks, lam

def optimize_mix(m,L,R,seeds,niter=1500):
    h=m//2
    def f(x):
        try:
            v,_,_,_,_=ab_mix(x,m,L,R)
            if not np.isfinite(v): return 1e3
            return v
        except Exception: return 1e3
    best=(1e3,None)
    for s in seeds:
        r=minimize(f,s,method='Nelder-Mead',options={'xatol':1e-9,'fatol':1e-13,'maxiter':niter,'maxfev':niter})
        if r.fun<best[0]: best=(r.fun,list(r.x))
    return best

def rand_seed(m,R,rng):
    h=m//2
    x=[]
    for r in range(R):
        v=rng.dirichlet(np.ones(h))
        x+= list(v*0.25 if m%2 else v*0.5)
    x+=list(rng.normal(0,1.5,R-1))
    return x
