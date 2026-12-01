import numpy as np
from fractions import Fraction as Fr
from exact import certify_system
from fast import basis_forms, build_GH, lh_nnls, make_P
def F5(L,lam):
    N=L*5; G,h=basis_forms(5,N); Pm=make_P(5)
    ks=[(0.0,1/3),(0.2,0.2)]   # width3 box ; uniform 1/5
    Gt,ht,P=build_GH(G,h,[(lam,)+ks[0],(1-lam,)+ks[1]],Pm)
    mu,res=lh_nnls(Gt,ht,N)
    return P*(5-res/2),mu
for L in (6,8,10,14):
    best=(9,None)
    for i in range(1,400):
        lam=i/400.0
        f,_=F5(L,lam)
        if f<best[0]: best=(f,lam)
    print(f"m=5 (width3,uniform) L={L} best F={best[0]:.9f} lam={best[1]:.4f}",flush=True)
lam=round(best[1],3)
f,mu=F5(6,lam)
out=certify_system(5,6,[(0,Fr(1,3),Fr(1,3),Fr(1,3),0),(Fr(1,5),)*5],[Fr(int(lam*1000),1000),1-Fr(int(lam*1000),1000)],mu)
print("certified m=5 L=6 pair lam=",lam," F=",float(out['F'])," exact=",out['F']," ok=",out['ok']," minrow=",out['minrow'])
