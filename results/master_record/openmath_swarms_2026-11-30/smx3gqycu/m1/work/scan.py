import numpy as np
from scipy.optimize import nnls
from mm import *

def D_pure(p,m,L):
    N=L*m; B=rows_for_kernel(p,m,L)
    y,res=nnls(B,np.ones(N)); return res**2

print("=== m=4: F(mu,nu)=P*(4-2D), L=1,2,3; pure curve nu=mu^2 vs interior ===")
for L in [1,2,3,4,8]:
    best=(9,None); bestpure=(9,None)
    for i in range(0,101):
        mu=0.5*i/100
        for k in range(0,101):
            vmax=mu*0.5-mu*mu
            nu=mu*mu+vmax*k/100
            if nu>mu*0.5+1e-15: continue
            D,_=D_moment(4,L,mu,0.0,[[nu-mu*mu,0],[0,0]])
            P=4*nu-2*mu+0.5
            F=P*(4-2*D)
            if F<best[0]: best=(F,(mu,nu,D,P))
            if k==0 and F<bestpure[0]: bestpure=(F,(mu,nu,D,P))
    print(f"L={L}: min over region F={best[0]:.6f} at mu,nu,D,P={best[1]}")
    print(f"       min over pure   F={bestpure[0]:.6f} at {bestpure[1]}")
