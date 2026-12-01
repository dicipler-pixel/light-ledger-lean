from exact import *
from fractions import Fraction as F
import json

def sym5(s,t): return [F(s),F(t),1-2*F(s)-2*F(t),F(t),F(s)]
def sym6(s,t): return [F(s),F(t),F(1,2)-F(s)-F(t),F(1,2)-F(s)-F(t),F(t),F(s)]

cases=[]
# m=5 L=3 best found: atoms (21/200,57/200),(1/3,1/7), lam 17/20
cases.append(("m5_L3",[sym5(F(21,200),F(57,200)),sym5(F(1,3),F(1,7))],[F(17,20),F(3,20)],5,3))
# m=6 L=3: atoms (1/15,1/15),(4/25,4/25), lam 23/100
cases.append(("m6_L3",[sym6(F(1,15),F(1,15)),sym6(F(4,25),F(4,25))],[F(23,100),F(77,100)],6,3))

out={}
for name,ks,ws,m,L in cases:
    r=Fval(ks,ws,m,L)
    D,ok,y,wvecs,G,h=D_exact(ks,ws,m,L)
    N=L*m
    rec=dict(name=name,m=m,L=L,N=N,weights=[str(w) for w in ws],
             kernels=[[str(x) for x in p] for p in ks],
             w_components=[[str(x) for x in wv] for wv in wvecs],
             y_dual=[str(x) for x in y],
             P=str(r['P']),D=str(r['D']),S=str(N-D),a=str(r['a']),b=str(r['b']),ab=str(r['ab']),
             ab_float=float(r['ab']),kkt_ok=ok,covering_bad=r['covering_bad'],min_covering_row=str(r['minrow']),
             sum_w_sq=[str(sum(x*x for x in wv)) for wv in wvecs])
    out[name]=rec
    print("="*70)
    print(name, "  ab =",r['ab'],"=",float(r['ab']))
    print("  P =",r['P'],"  a = mP =",r['a'],"  D =",r['D'],"  b =",r['b'])
    print("  KKT ok:",ok,"  covering rows < 1:",r['covering_bad']," min row =",r['minrow'])
    print("  |w^r|^2 =",[sum(x*x for x in wv) for wv in wvecs])
    print("  weights sum:",sum(ws))
    # verify sum_r lam_r |w^r|^2 = N - D
    tot=sum(w*sum(x*x for x in wv) for w,wv in zip(ws,wvecs))
    print("  sum lam|w|^2 =",tot,"  N-D =",N-D)
json.dump(out,open('witnesses.json','w'),indent=1)
