import numpy as np
from scipy.optimize import nnls
from mm import *

def D_direct(kernels,weights,m,L):
    N=L*m
    blocks=[]; 
    for p,w in zip(kernels,weights):
        blocks.append(np.sqrt(w)*rows_for_kernel(p,m,L))
    M=np.vstack(blocks); r=np.concatenate([np.sqrt(w)*np.ones(N) for w in weights])
    y,res=nnls(M,r); return res**2

# sanity: moment formula vs direct for a 2-kernel mixture at m=4
for (s1,s2,lam) in [(0.1,0.4,0.5),(0.0,0.5,0.3),(0.2,0.2,0.5)]:
    mu=lam*s1+(1-lam)*s2; nu=lam*s1*s1+(1-lam)*s2*s2
    for L in [1,2,3]:
        d1=D_direct([np.array([s1,0.5-s1,0.5-s1,s1]),np.array([s2,0.5-s2,0.5-s2,s2])],[lam,1-lam],4,L)
        d2,_=D_moment(4,L,mu,0.0,[[nu-mu*mu,0],[0,0]])
        print(f"m4 mix s=({s1},{s2}) lam={lam} L={L}: direct={d1:.12f} moment={d2:.12f} diff={d1-d2:.2e}")

# L-monotonicity of D, several kernels
print("\nL-monotonicity of D (should be nondecreasing):")
for name,p in [("unif4",np.array([.25,.25,.25,.25])),("s=.1 m4",np.array([.1,.4,.4,.1])),
               ("unif5",np.array([.2]*5)),("s=t=.1 m5",np.array([.1,.1,.6,.1,.1])),
               ("unif6",np.array([1/6]*6))]:
    m=len(p); ds=[D_direct([p],[1.0],m,L) for L in [1,2,3,4]]
    print(name, ["%.10f"%d for d in ds])
