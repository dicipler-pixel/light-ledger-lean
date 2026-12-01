import numpy as np, core, itertools
from fractions import Fraction as Fr
from scipy.optimize import minimize

def fbox(m,l):
    lo=(m-l)//2
    p=np.zeros(m)
    p[lo:lo+l]=1.0/l
    return p

def abF(m,N,kerns,lams):
    y=core.dual_float(m,N,kerns,lams)
    kf=[[float(x) for x in k] for k in kerns]
    w=core.w_from_y(m,N,kf,y)
    S=sum(float(lams[r])*float(np.dot(w[r],w[r])) for r in range(len(kerns)))
    P=sum(float(lams[r])*float(np.dot([float(x) for x in kerns[r]],[float(x) for x in kerns[r]])) for r in range(len(kerns)))
    return P*(m+2*S-2*N)

print("m  best-pair(ls,lams)  ab   | best-single ab")
for m in range(2,15,2):
    lens=[l for l in range(1,m+1) if (m-l)%2==0]
    best=(9,None)
    for l1,l2 in itertools.combinations_with_replacement(lens,2):
        kerns=[fbox(m,l1),fbox(m,l2)]
        for t in np.linspace(0.0,1.0,41)[1:-1]:
            lams=[t,1-t]
            v=abF(m,m,kerns,lams)
            if v<best[0]: best=(v,(l1,l2,round(t,3)))
    single=min(abF(m,m,[fbox(m,l)],[1.0]) for l in lens)
    print(m, best, " single:",round(single,6))
