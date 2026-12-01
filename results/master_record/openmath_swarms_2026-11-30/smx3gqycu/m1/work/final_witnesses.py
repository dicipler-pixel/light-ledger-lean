from exact import *
from fractions import Fraction as F
import json
def sym5(s,t): return [F(s),F(t),1-2*F(s)-2*F(t),F(t),F(s)]
def sym6(s,t): return [F(s),F(t),F(1,2)-F(s)-F(t),F(1,2)-F(s)-F(t),F(t),F(s)]
cases=[]
cases.append(("m5_L3",[sym5(F(21,200),F(57,200)),sym5(F(1,3),F(1,7))],[F(17,20),F(3,20)],5,3))
cases.append(("m5_L8",[sym5(F(5,52),F(9,50)),sym5(F(3,16),F(6,25))],[F(1,2),F(1,2)],5,8))
cases.append(("m6_L3",[sym6(F(1,15),F(1,15)),sym6(F(4,25),F(4,25))],[F(23,100),F(77,100)],6,3))
out={}
for name,ks,ws,m,L in cases:
    r=Fval(ks,ws,m,L)
    D,ok,y,wvecs,G,h=D_exact(ks,ws,m,L)
    N=L*m
    assert ok and r['covering_bad']==0, (name,ok,r['covering_bad'])
    out[name]=dict(name=name,m=m,L=L,N=N,weights=[str(w) for w in ws],
        kernels=[[str(x) for x in p] for p in ks],
        w_components=[[str(x) for x in wv] for wv in wvecs],
        y_dual=[str(x) for x in y],
        P=str(r['P']),D=str(r['D']),a=str(r['a']),b=str(r['b']),ab=str(r['ab']),ab_float=float(r['ab']))
    print(name,"ab =",float(r['ab'])," P=",float(r['P'])," a=",float(r['a'])," b=",float(r['b'])," D=",float(r['D'])," |y|_0=",sum(1 for t in y if t>0),"of",N+1)
json.dump(out,open('witnesses.json','w'),indent=1)
print("saved")
