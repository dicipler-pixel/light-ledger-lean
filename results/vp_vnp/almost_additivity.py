"""Almost-additivity: the tree bound in its cleanest form (verified here).
For splits A_e of a tree with weights w_e and W = sum w_e,
    Q = W * sum_e w_e Phi(A_e) - sum_{e<f} w_e w_f Phi(A_e xor A_f),
so Q >= 0 on the orthant is exactly
    sum_{e<f} w_e w_f Phi(A_e xor A_f)  <=  W * sum_e w_e Phi(A_e).
Phi has the closed forms
    Phi(U) = 10 m(16-m) - 19 r(U) = 19 n1(U) - 9 m(16-m)
           = 640 - (5/2)(16-2m)^2 - (19/2) sum over the six rank-2 v of |U xor (U+v)|
with m = |U|, r the rank-2 and n1 the rank-1 pairs crossing U."""
import itertools
import numpy as np
def rk(x):
    a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
    if x==0: return 0
    return 2 if (a*d-b*c)%2 else 1
C=np.zeros((16,16),dtype=np.int64)
for x in range(16):
    for y in range(16):
        if x!=y: C[x,y]=10 if rk(x^y)==1 else (-9 if rk(x^y)==2 else 0)
IDX=np.array(list(itertools.combinations(range(16),2)))
CLS=np.array([rk(i^j) for i,j in IDX]); M1=CLS==1; M2=CLS==2
def Phi(mask):
    ins=np.array([(mask>>i)&1 for i in range(16)],dtype=bool)
    cr=ins[IDX[:,0]]^ins[IDX[:,1]]
    return int(10*(cr&M1).sum()-9*(cr&M2).sum())
def closed_forms(mask):
    m=bin(mask).count('1')
    ins=np.array([(mask>>i)&1 for i in range(16)],dtype=bool)
    cr=ins[IDX[:,0]]^ins[IDX[:,1]]
    n1=int((cr&M1).sum()); n2=int((cr&M2).sum())
    inv=[v for v in range(1,16) if rk(v)==2]
    tot=0
    U=set(i for i in range(16) if (mask>>i)&1)
    for v in inv:
        tot+=len(U ^ set(i^v for i in U))
    return [10*m*(16-m)-19*n2, 19*n1-9*m*(16-m), int(640-2.5*(16-2*m)**2-9.5*tot)]
if __name__=="__main__":
    bad=0
    for S in range(1,(1<<16)-1):
        if Phi(S)!=closed_forms(S)[0] or Phi(S)!=closed_forms(S)[1]: bad+=1
    print("closed forms on all 65,535 cuts: mismatches",bad)
    rng=np.random.default_rng(5); worst=0.0
    for _ in range(400):
        nv=int(rng.integers(2,7)); par=[-1]+[int(rng.integers(0,v)) for v in range(1,nv)]
        lab=[int(rng.integers(0,nv)) for _ in range(16)]
        sp={}
        for v in range(1,nv):
            m=0
            for i in range(16):
                x=lab[i]
                while x!=-1 and x!=v: x=par[x]
                if x==v: m|=1<<i
            sp[v]=m
        edges=list(range(1,nv)); w={v:float(rng.random()*2+0.2) for v in edges}; W=sum(w.values())
        ins={v:np.array([(sp[v]>>i)&1 for i in range(16)],dtype=bool) for v in edges}
        Q=0.0
        for a in edges:
            for b in edges:
                both=(ins[a][IDX[:,0]]^ins[a][IDX[:,1]])&(ins[b][IDX[:,0]]^ins[b][IDX[:,1]])
                Q+=w[a]*w[b]*int(10*(both&M1).sum()-9*(both&M2).sum())
        rhs=W*sum(w[e]*Phi(sp[e]) for e in edges)-sum(w[a]*w[b]*Phi(sp[a]^sp[b]) for a in edges for b in edges if a<b)
        worst=max(worst,abs(Q-rhs)/max(1.0,abs(Q)))
    print("reformulation on 400 random trees: worst relative error %.2e"%worst)
