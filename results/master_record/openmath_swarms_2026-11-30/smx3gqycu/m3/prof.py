import numpy as np, core
from scipy.optimize import minimize
from fractions import Fraction as Fr

def fbox(m,l):
    lo=(m-l)//2; p=np.zeros(m); p[lo:lo+l]=1.0/l; return p

def abd(m,kerns,lams): return core.ab_float(m,m,kerns,lams)[0]

def opt_profile(m,nstarts=15,seed=1,odd=False):
    lens=[l for l in range(1,m+1) if (m-l)%2==0]
    K=len(lens); kerns=[fbox(m,l) for l in lens]
    rs=np.random.RandomState(seed); best=(9,None)
    def f(lam): return abd(m,kerns,list(lam))
    cons=[{'type':'eq','fun':lambda lam: lam.sum()-1.0}]
    for k in range(nstarts):
        lam0=rs.dirichlet(np.ones(K)*0.7)
        if k==0: lam0=np.array([l**3 for l in lens],float); lam0/=lam0.sum()
        if k==1: lam0=np.ones(K)/K
        try:
            res=minimize(f,lam0,method='SLSQP',bounds=[(1e-8,1.0)]*K,constraints=cons,
                        options=dict(maxiter=600,ftol=1e-14))
        except Exception: continue
        if res.fun<best[0]: best=(float(res.fun),np.array(res.x))
    return best[0],best[1],lens

print("m  n  best-profile-ab   8/9+8/(9m^2)   c=(ab-8/9)m^2   lambda(rounded)")
for m in [4,6,8,10,12,14]:
    f,lam,lens=opt_profile(m,12,seed=m)
    c=(f-8/9)*m*m
    print(m,len(lens),round(f,7),round(8/9+8/(9*m*m),7),round(c,5),
          [ (l,round(float(x),4)) for l,x in zip(lens,lam) if x>1e-3])
