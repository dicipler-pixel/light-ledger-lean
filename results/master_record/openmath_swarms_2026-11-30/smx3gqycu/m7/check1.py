import numpy as np
from lib import nnls_res, primal_slsqp, certify
# cross-check dual vs primal on a few systems
cases = [
 (4,3,[(0.0,0.5,0.5,0.0)],[1.0]),
 (4,3,[(0.1,0.4,0.4,0.1)],[1.0]),
 (4,3,[(0.0,0.5,0.5,0.0),(0.25,0.25,0.25,0.25)],[0.5,0.5]),
 (5,3,[(0.1,0.2,0.4,0.2,0.1)],[1.0]),
 (5,3,[(0.0,0.3,0.4,0.3,0.0),(0.2,0.2,0.2,0.2,0.2)],[0.5,0.5]),
 (6,3,[(0.0,0.2,0.3,0.3,0.2,0.0),(1/6,1/6,1/6,1/6,1/6,1/6)],[0.5,0.5]),
]
for m,L,ks,ls in cases:
    N=L*m
    mu,res = nnls_res(m,N,ks,ls)
    ddual = -res/4
    dpri, minrow = primal_slsqp(m,N,ks,ls)
    P = sum(l*sum(x*x for x in p) for l,p in zip(ls,ks))
    print(f"m={m} L={L} d_dual={ddual:.10f} d_primal={dpri:.10f} minrow={minrow:.2e} P={P:.6f} F={P*(m+2*ddual):.10f}")
