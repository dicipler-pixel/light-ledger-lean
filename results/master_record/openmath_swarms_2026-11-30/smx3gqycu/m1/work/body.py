import numpy as np, sys, time
from scipy.optimize import differential_evolution
from mm import *

def F_body(m,L,x):
    ms,mt,css,cst,ctt=x
    # feasibility penalties
    pen=0.0
    if ms<0: pen+=-ms
    if mt<0: pen+=-mt
    if ms+mt>0.5: pen+=ms+mt-0.5
    Es2=css+ms*ms; Est=cst+ms*mt; Et2=ctt+mt*mt
    M=np.array([[Es2,Est,ms],[Est,Et2,mt],[ms,mt,1.0]])
    ev=np.linalg.eigvalsh(M)
    if ev[0]<-1e-12: pen+=-ev[0]
    # localizing (1-2s-2t)>=0, s(1-2s-2t)>=0, t(1-2s-2t)>=0
    l0=1-2*ms-2*mt
    l1=ms-2*Es2-2*Est
    l2=mt-2*Est-2*Et2
    for v in (l0,l1,l2):
        if v<0: pen+=-v
    if pen>1e-12: return 5.0+50*pen
    cov=[[css,cst],[cst,ctt]]
    D,_=D_moment(m,L,ms,mt,cov)
    P=P_of(m,ms,mt,cov)
    return P*(m-2*D)

if __name__=="__main__":
    m=int(sys.argv[1]); L=int(sys.argv[2]); seed=int(sys.argv[3])
    bounds=[(0,0.5),(0,0.5),(0,0.0625),(-0.0625,0.0625),(0,0.0625)]
    t0=time.time()
    res=differential_evolution(lambda x:F_body(m,L,x),bounds,seed=seed,maxiter=3000,popsize=50,tol=1e-13,polish=True)
    print(f"m={m} L={L}: relaxed-body min F={res.fun:.10f} at {np.round(res.x,8)}  ({time.time()-t0:.0f}s)")
