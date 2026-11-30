import numpy as np
from scipy.optimize import minimize, LinearConstraint
from fractions import Fraction as F

def scipy_D(m,L,lam,ps,num=True):
    N=L*m
    A=np.zeros((N+1,N))
    for q in range(N+1):
        for i in range(m):
            j=q+i
            if j<N: A[q,j]+=1.0
    # dual D = min_{y>=0} sum_r lam_r sum_j (1 - z_j)^2, z_j = sum_q p^r_{j-q} y_q
    def f(y):
        tot=0.0
        for r,p in enumerate(ps):
            z=np.zeros(N)
            for q in range(N):
                if y[q]==0: continue
                for i in range(m):
                    j=q+i
                    if j<N: z[j]+=p[i]*y[q]
            tot+=lam[r]*np.sum((1-z)**2)
        return tot
    best=None
    for s in range(8):
        rng=np.random.default_rng(s)
        y0=np.abs(rng.normal(size=N))*0.3
        res=minimize(f,y0,method='L-BFGS-B',bounds=[(0,None)]*N,options={'maxiter':50000,'ftol':1e-20,'gtol':1e-14})
        if best is None or res.fun<best: best=res.fun
    return best

def primal_S(m,L,lam,ps):
    N=L*m; nv=len(ps)*N
    A=np.zeros((N+1,nv))
    const=np.zeros(N+1)
    for q in range(N+1):
        for r,p in enumerate(ps):
            for i in range(m):
                j=q+i
                if j<N: A[q, r*N+j]+=lam[r]*p[i]
                else: const[q]+=lam[r]*p[i]
    def obj(x):
        tot=0.0
        for r in range(len(ps)):
            tot+=lam[r]*np.sum(x[r*N:(r+1)*N]**2)
        return tot
    cons=LinearConstraint(A, 1.0-const, np.inf)
    best=None
    for s in range(6):
        rng=np.random.default_rng(100+s)
        x0=np.abs(rng.normal(size=nv))*0.05
        res=minimize(obj,x0,constraints=[cons],method='SLSQP',options={'maxiter':3000,'ftol':1e-16})
        if best is None or res.fun<best: best=res.fun
    return best

cases = {
 "delta m=4 centre2 (0,.5,.5,0)": (4,1,[1.0],[[0,.5,.5,0]]),
 "delta m=4 L=2": (4,2,[1.0],[[0,.5,.5,0]]),
 "delta m=6 (0,0,.5,.5,0,0)": (6,1,[1.0],[[0,0,.5,.5,0,0]]),
 "delta m=6 L=3": (6,3,[1.0],[[0,0,.5,.5,0,0]]),
 "delta m=5 centre": (5,1,[1.0],[[0,0,1,0,0]]),
 "delta m=3 centre": (3,1,[1.0],[[0,1,0]]),
 "m=4 box (1/4 each) L=1": (4,1,[1.0],[[.25]*4]),
}
for name,(m,L,lam,ps) in cases.items():
    D=scipy_D(m,L,lam,ps); S=primal_S(m,L,lam,ps); N=L*m
    print(f"{name:36s}: D(dual, scipy) = {D:.10f}  | S(primal, scipy) = {S:.10f}  => N-S = {N-S:.10f}  | m/2 = {m/2}  | bound(m6) = {(m-1)/2 if m%2 else (2*m-3)/4}")
