from fractions import Fraction as Fr
import core, numpy as np
from scipy.optimize import minimize

def box(m,l,height=None):
    """centred box of length l in window m, symmetric about (m-1)/2"""
    assert (m-l)%2==0
    lo=(m-l)//2
    h=Fr(1,l) if height is None else height
    p=[Fr(0)]*m
    for i in range(lo,lo+l): p[i]=h
    return p

def sym_box(m,l):
    return [ (j-l)//2 for j in range(0)] # unused

def family(n, lens=None, odd=False):
    m=2*n
    if lens is None:
        lens=[2*l for l in range(1,n+1)] if not odd else [2*l-1 for l in range(1,n+1)]
    return m, [box(m,l) for l in lens]

def ab_of_weights(m,kerns,lams):
    return core.ab_float(m,m,kerns,lams)

def optimize_lams(m,kerns,lams0=None,n_it=400):
    K=len(kerns)
    if lams0 is None: lams0=np.ones(K)/K
    def z2lams(z):
        e=np.exp(z-z.max()); return e/e.sum()
    def obj(z):
        lams=[Fr(float(x)).limit_denominator(10**9) for x in z2lams(z)]
        if any(x<=0 for x in lams): return 10.0
        ab,_,_=core.ab_float(m,m,kerns,lams)
        return ab
    best=None
    for trial in range(6):
        z0=np.log(np.array([float(x) for x in lams0]))+ (np.random.RandomState(trial).randn(K)*0.8)
        res=minimize(obj,z0,method='Nelder-Mead',options=dict(maxiter=n_it*n_it,xatol=1e-10,fatol=1e-13))
        if best is None or res.fun<best.fun: best=res
    lams=[Fr(float(x)).limit_denominator(10**9) for x in z2lams(best.x)]
    return best.fun, lams

np.random.seed(0)
print("m  n  uniform-ab  opt-ab   law 8/9+8/(9m^2)   8/9+c/m^2 (c from opt)")
for n in range(1,9):
    m,kerns=family(n)
    lamu=[Fr(1,len(kerns))]*len(kerns)
    abu,_,_=core.ab_float(m,m,kerns,lamu)
    f,lams=optimize_lams(m,kerns)
    abex,S,P=core.ab_exact(m,m,kerns,lams)
    c=(float(abex)-8/9)*m*m
    print(m, n, round(abu,6), round(float(abex),8), " law:",round(8/9+8/(9*m*m),6), " c=",round(c,5), " lams:",[str(x) for x in lams])
