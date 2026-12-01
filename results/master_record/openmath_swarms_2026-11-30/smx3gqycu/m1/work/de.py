import numpy as np, sys, time
from scipy.optimize import differential_evolution
from mm import *
from search2 import F_atoms, obj

m=int(sys.argv[1]); L=int(sys.argv[2]); n=int(sys.argv[3]); seed=int(sys.argv[4])
bounds=[(0,0.5),(0,0.5)]*n+[(-4,4)]*(n-1)
t0=time.time()
res=differential_evolution(lambda x: obj(x,m,L,n),bounds,seed=seed,maxiter=2000,popsize=40,tol=1e-12,
                           polish=True,workers=1,updating='immediate')
e=np.exp(res.x[2*n:]-np.max(res.x[2*n:])); w=e/e.sum()
print(f"m={m} L={L} R={n}: DE F={res.fun:.10f} atoms={[(round(res.x[2*k],7),round(res.x[2*k+1],7)) for k in range(n)]} w={np.round(w,7)} ({time.time()-t0:.0f}s)")
