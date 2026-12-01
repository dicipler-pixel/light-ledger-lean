import numpy as np
from scipy.optimize import nnls
from mm import *
def sym5(s,t): return np.array([s,t,1-2*s-2*t,t,s])
def sym6(s,t): return np.array([s,t,0.5-s-t,0.5-s-t,t,s])
def D_direct(kernels,weights,m,L):
    N=L*m; blocks=[]
    for p,w in zip(kernels,weights): blocks.append(np.sqrt(w)*rows_for_kernel(p,m,L))
    M=np.vstack(blocks); r=np.concatenate([np.sqrt(w)*np.ones(N) for w in weights])
    y,res=nnls(M,r); return res**2
for m,sym in [(5,sym5),(6,sym6)]:
    for (a1,a2,lam) in [((0.1,0.2),(0.3,0.1),0.5),((0.05,0.3),(0.2,0.05),0.25)]:
        for L in [1,2,3]:
            d1=D_direct([sym(*a1),sym(*a2)],[lam,1-lam],m,L)
            ms=lam*a1[0]+(1-lam)*a2[0]; mt=lam*a1[1]+(1-lam)*a2[1]
            css=lam*(a1[0]-ms)**2+(1-lam)*(a2[0]-ms)**2
            cst=lam*(a1[0]-ms)*(a1[1]-mt)+(1-lam)*(a2[0]-ms)*(a2[1]-mt)
            ctt=lam*(a1[1]-mt)**2+(1-lam)*(a2[1]-mt)**2
            d2,_=D_moment(m,L,ms,mt,[[css,cst],[cst,ctt]])
            print(f"m={m} L={L} {a1},{a2},lam={lam}: direct={d1:.12f} moment={d2:.12f} diff={d1-d2:.2e}")
for m,sym in [(5,sym5),(6,sym6)]:
    p=sym(0.13,0.21)
    print(f"m={m} P direct={sum(p*p):.12f} P_of={P_of(m,0.13,0.21,[[0,0],[0,0]]):.12f}")
