import numpy as np, random, sys
from scipy.optimize import minimize
from qp import rz_float

def build(m, x):
    """x of length h-1 (h=ceil(m/2)) -> symmetric probability kernel, or None"""
    h=(m+1)//2
    p=list(x)+[0.0]
    if m%2==0:
        p[h-1]=0.5-sum(x)
        full=p+list(reversed(p))
    else:
        p[h-1]=1.0-2*sum(x)
        full=p[:-1]+list(reversed(p))
    if min(full)<-1e-13 or abs(sum(full)-1)>1e-9: return None
    return [max(v,0.0) for v in full]

def abf(x,m,L,R):
    h=(m+1)//2 -1   # number of free params per kernel
    comps=[]; tot=0.0
    for i in range(R-1):
        p=build(m,x[i*h:(i+1)*h]); lam=x[R*h-h+i]
        if p is None or lam<=1e-9: return 5.0
        comps.append((lam,p)); tot+=lam
    p=build(m,x[(R-1)*h:R*h])
    if p is None or 1-tot<=1e-9: return 5.0
    comps.append((1-tot,p))
    Rz,_=rz_float(comps,m,L)
    P=sum(w*sum(v*v for v in pp) for w,pp in comps)
    return P*(m-2*Rz)

def mkstart(m,R,seed):
    rng=random.Random(seed)
    h=(m+1)//2-1
    x=[]
    for i in range(R):
        kind = i%3
        if kind==0:   # near uniform
            vals=[1.0/(2*((m+1)//2)) * (1+0.3*(rng.random()-0.5)) for _ in range(h)]
        elif kind==1: # concentrated middle
            vals=[0.0]*h
            w=rng.randint(1,max(1,h))
            for j in range(min(w,h)): vals[j]=0.5/w*2*0.5
        else:
            vals=[rng.random()*0.4/h for _ in range(h)]
        x+=vals
    x+=[rng.random()*0.8 for _ in range(R-1)]
    return np.array(x)

m=int(sys.argv[1]); L=int(sys.argv[2]); R=int(sys.argv[3]); nt=int(sys.argv[4])
best=(5,None)
for s in range(nt):
    x0=mkstart(m,R,s)
    f=lambda v: abf(v,m,L,R)
    res=minimize(f,x0,method='Nelder-Mead',options={'maxiter':4000,'maxfev':9000,'xatol':1e-10,'fatol':1e-13})
    if res.fun<best[0]: best=(res.fun,res.x.copy())
print("m=%d L=%d R=%d best ab=%.8f"%(m,L,R,best[0]),flush=True)
h=(m+1)//2-1
print("  kernels:",[ (round(best[1][R*h-h+i],4), [round(v,4) for v in build(m,best[1][i*h:(i+1)*h])]) for i in range(R)],flush=True)
