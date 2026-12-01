import numpy as np
from scipy.optimize import nnls
from mm import *

def sym5(s,t): return np.array([s,t,1-2*s-2*t,t,s])
def sym6(s,t): return np.array([s,t,0.5-s-t,0.5-s-t,t,s])

def D_pure(p,m,L):
    N=L*m; B=rows_for_kernel(p,m,L)
    y,res=nnls(B,np.ones(N)); return res**2

for m in [5,6]:
    print(f"=== m={m}: pure kernels, F=P*(m-2D) ===")
    for L in [1,2,3,4]:
        best=(9,None); ng=40
        for i in range(ng+1):
            for j in range(ng+1-i):
                s=0.5*i/ng; t=0.5*j/ng
                p=sym5(s,t) if m==5 else sym6(s,t)
                D=D_pure(p,m,L); P=sum(p*p); F=P*(m-2*D)
                if F<best[0]: best=(F,(s,t,D,P))
        print(f"  L={L}: min F={best[0]:.6f} at s,t=({best[1][0]:.4f},{best[1][1]:.4f}) D={best[1][2]:.6f} P={best[1][3]:.6f}")
