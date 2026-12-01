import numpy as np, itertools, sys
from scipy.optimize import nnls, minimize
from mm import *

def F_mix_atoms(m,L,atoms,weights):
    # atoms list of (s,t); weights list
    ms=sum(w*a[0] for w,a in zip(weights,atoms)); mt=sum(w*a[1] for w,a in zip(weights,atoms))
    css=cst=ctt=0.0
    for w,a in zip(weights,atoms):
        ds=a[0]-ms; dt=a[1]-mt
        css+=w*ds*ds; cst+=w*ds*dt; ctt+=w*dt*dt
    D,_=D_moment(m,L,ms,mt,[[css,cst],[cst,ctt]])
    P=P_of(m,ms,mt,[[css,cst],[cst,ctt]])
    return P*(m-2*D), D, P

def search(m,L,natoms,ntry=400,seed=0):
    rng=np.random.default_rng(seed)
    best=(9,None)
    for it in range(ntry):
        pts=[]
        for k in range(natoms):
            s=rng.uniform(0,0.5); t=rng.uniform(0,0.5-s)
            pts.append((s,t))
        w=rng.dirichlet(np.ones(natoms))
        f,_,_=F_mix_atoms(m,L,pts,list(w))
        if f<best[0]: best=(f,(pts,list(w)))
    return best

for (m,L,natoms) in [(5,3,2),(5,8,2),(5,3,3),(6,3,2),(6,3,3),(6,8,3)]:
    b=search(m,L,natoms,ntry=300,seed=L*7+natoms)
    print(f"m={m} L={L} R={natoms}: best F={b[0]:.6f}", "atoms=",[(round(a[0],4),round(a[1],4)) for a in b[1][0]],"w=",[round(x,4) for x in b[1][1]])
    # local refine
    def unpack(x):
        pts=[(x[2*k],x[2*k+1]) for k in range(natoms)]
        # softmax weights
        e=np.exp(x[2*natoms:]); w=list(e/e.sum()); return pts,w
    def obj(x):
        pts,w=unpack(x); 
        if any(a<0 or b_<0 or a+b_>0.5 for (a,b_) in pts): return 10.0
        f,_,_=F_mix_atoms(m,L,pts,w); return f
    x0=np.array([c for a in b[1][0] for c in a]+[0.0]*(natoms))
    r=minimize(obj,x0,method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-10,'fatol':1e-12})
    print("    refined F=%.6f"%r.fun,"x=",np.round(r.x,5))
