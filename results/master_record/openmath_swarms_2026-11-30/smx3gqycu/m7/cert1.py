import numpy as np, time
from fractions import Fraction as Fr
from fast import basis_forms, build_GH, lh_nnls, make_P
from exact import certify_system

def run(m,L,ks,ls,tag):
    N=L*m; G,h=basis_forms(m,N); Pm=make_P(m)
    terms=[(float(ls[r]),float(ks[r][0]),float(ks[r][1])) for r in range(len(ks))]
    Gt,ht,P=build_GH(G,h,terms,Pm)
    mu,res=lh_nnls(Gt,ht,N)
    kern=[]
    for (s,t) in ks:
        if m%2==1: kern.append((s,t,1-2*s-t*2,t,s))
        else: kern.append((s,t,0.5-s-t,0.5-s-t,t,s))
    # rationalise kernel params: caller passes exact rationals
    t0=time.time()
    out=certify_system(m,L,[tuple(Fr(x) for x in p) for p in kern],
                       [Fr(x) for x in ls], mu)
    print(f"{tag}: L={L} N={N} F={float(out['F']):.12f} exact F={out['F']}")
    print(f"    S={out['S']} ok={out['ok']} minrow={float(out['minrow']):.3e} support={out['nmu']} time={time.time()-t0:.1f}s")
    return out

def box(m,w):
    p=[Fr(0)]*m; s=(m-w)//2
    for i in range(s,s+w): p[i]=Fr(1,w)
    return p

# m=6 : nested boxes, lam = (1,8,27)/36, L=6
run(6,6,[(0,0),(0,Fr(1,4)),(Fr(1,6),Fr(1,6))],[Fr(1,36),Fr(8,36),Fr(27,36)],"m=6 boxes l^3")
# m=4 : nested boxes, lam=(1,8)/9, L=6  (project's ~0.926)
run(4,6,[(0,0),(Fr(1,4),0)],[Fr(1,9),Fr(8,9)],"m=4 boxes l^3")
