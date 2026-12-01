import numpy as np
from scipy.optimize import nnls, minimize

def buildH(kernels, lam, L):
    R=len(kernels); m=len(kernels[0]); N=L*m
    H=np.zeros((N,N)); b=np.zeros(N)
    for r in range(R):
        p=np.array(kernels[r],dtype=float); l=lam[r]
        for j in range(N):
            for jp in range(N):
                # (C_r C_r^T)_{j,j'} = sum_i p[i-j]p[i-j']
                lo=max(j,jp); hi=min(N-1, min(j,jp)+m-1)
                s=0.0
                for i in range(lo,hi+1):
                    s+=p[i-j]*p[i-jp]
                H[j,jp]+=l*s
        for q in range(N):
            b[q]+=l*sum(p[i] for i in range(m) if q+i<N)
    return H,b,N,m

def Dfast(kernels,lam,L,H=None,bb=None):
    R=len(kernels); m=len(kernels[0]); N=L*m
    if H is None: H,bb,N,m=buildH(kernels,lam,L)
    A=np.zeros((R*N,N)); rhs=np.zeros(R*N)
    for r in range(R):
        s=lam[r]**0.5; p=kernels[r]
        for i in range(N):
            for j in range(max(0,i-m+1),i+1):
                A[r*N+i,j]=s*p[i-j]
            rhs[r*N+i]=s
    z,res=nnls(A,rhs)
    return res*res

def ab_of(pars, m, L, mode='single'):
    """pars: free params of the symmetric kernel(s)."""
    h=m//2
    if len(pars)!=h:
        raise ValueError
    if m%2==0:
        p=list(pars)+list(pars[::-1])
    else:
        p=list(pars)+[1-2*sum(pars)]+list(pars[::-1])
    if any(x<-1e-12 for x in p): return 1e3
    p=[max(x,0.0) for x in p]; tot=sum(p); p=[x/tot for x in p]
    D=Dfast([p],[1.0],L)
    P=sum(x*x for x in p)
    return P*(m-2*D), D, P, p

def refine(m,L,start):
    h=m//2
    def f(x):
        try:
            v,_,_,_=ab_of(list(x),m,L)
        except Exception:
            return 1e3
        return v
    best=None
    simplex=np.array([start]+[list(np.array(start)+1e-3*np.eye(h)[i]) for i in range(h)])
    r=minimize(f,start,method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-14,'maxiter':4000,
                                                     'initial_simplex':simplex})
    return r.x, r.fun
