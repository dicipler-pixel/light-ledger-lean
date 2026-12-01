import numpy as np, itertools, random
from scipy.optimize import nnls
from fractions import Fraction as Fr

def Dval(kernels, lam, L):
    R=len(kernels); m=len(kernels[0]); N=L*m
    A=np.zeros((R*N,N)); rhs=np.zeros(R*N)
    for r in range(R):
        s=lam[r]**0.5
        p=kernels[r]
        for i in range(N):
            for j in range(max(0,i-m+1), i+1):
                A[r*N+i, j]=s*p[i-j]
            rhs[r*N+i]=s
    z,res=nnls(A,rhs)
    D=res*res
    P=sum(lam[r]*sum(x*x for x in kernels[r]) for r in range(R))
    return D, P, z

def abval(kernels,lam,L):
    m=len(kernels[0]); D,P,z=Dval(kernels,lam,L)
    return P*(m-2*D), D/m, P, z

def sym(m,pars):
    """build symmetric kernel of length m from free parameters (list of length m//2)."""
    if m%2==0:
        h=m//2; p=list(pars)+list(reversed(pars)); return p
    else:
        h=m//2; return list(pars)+[1-2*sum(pars)]+list(reversed(pars))

best=[]
def rec(tag,kernels,lam,L):
    ab,dm,P,z=abval(kernels,lam,L)
    best.append((ab,dm,tag,kernels,lam,L))

D=16
for m in [3,4,5,6,7]:
    h=m//2
    if m%2==0:
        pts=[]
        # symmetric even: p=(a1..ah, ah..a1), sum=2*sum(a)=1 -> sum(a)=1/2
        for comb in itertools.product(range(D+1),repeat=h):
            if sum(comb)==D//2: pts.append([c/D for c in comb])
    else:
        pts=[]
        for comb in itertools.product(range(D+1),repeat=h):
            if sum(comb)<=D//2: pts.append([c/D for c in comb])
    print(m,'grid points',len(pts), flush=True)
    for L in [1,2,3]:
        for pars in pts:
            p=sym(m,pars)
            if any(x<0 for x in p): continue
            rec((m,L,tuple(pars)),[p],[1.0],L)
best.sort(key=lambda t:t[0])
print('--- lowest ab (single kernels, L<=3) ---')
for ab,dm,tag,k,lam,L in best[:12]:
    print(f'ab={ab:.6f} D/m={dm:.4f} m={tag[0]} L={L} pars={tag[2]} p={[round(x,4) for x in k[0]]}')
best.sort(key=lambda t:-t[1])
print('--- largest D/m ---')
for ab,dm,tag,k,lam,L in best[:12]:
    print(f'D/m={dm:.4f} ab={ab:.6f} m={tag[0]} L={L} pars={tag[2]} p={[round(x,4) for x in k[0]]}')
