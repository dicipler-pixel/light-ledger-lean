import numpy as np
from fractions import Fraction as Fr
from lib import nnls_res
from exact import certify_system
from fast import basis_forms, build_GH, lh_nnls, make_P

def F5(L,lam):
    N=L*5; G,h=basis_forms(5,N); Pm=make_P(5)
    ks=[(0.0,1/3),(0.2,0.0)]   # width3 box (0,1/3,1/3,1/3,0) ; width5 uniform
    Gt,ht,P=build_GH(G,h,[(lam,)+ks[0],(1-lam,)+ks[1]],Pm)
    mu,res=lh_nnls(Gt,ht,N)
    return P*(5-res/2),mu
for L in (6,8,10):
    best=(9,None)
    for i in range(1,200):
        lam=i/200.0
        f,_=F5(L,lam)
        if f<best[0]: best=(f,lam)
    print(f"m=5 pair(width3,width5) L={L} best F={best[0]:.9f} lam={best[1]:.3f}",flush=True)
# certify at L=6 with rational lam
lam=round(best[1],2)
f,mu=F5(6,lam)
out=certify_system(5,6,[(0,Fr(1,3),Fr(1,3),Fr(1,3),0),(Fr(1,5),)*5],[Fr(int(lam*100),100),1-Fr(int(lam*100),100)],mu)
print("certified m=5 L=6 box pair lam=",lam," F=",float(out['F'])," ok=",out['ok']," minrow=",float(out['minrow']))
