"""Hill-climb over laminar split families, seeded at the 5/3 star, with exact weight
optimisation. A state is a list of pairwise-laminar frozensets (the tree's splits)."""
import itertools, random, numpy as np
from fractions import Fraction as Fr
pts=list(range(16))
def rk(x):
    a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
    if x==0: return 0
    return 2 if (a*d-b*c)%2 else 1
pairs=list(itertools.combinations(pts,2))
cls=np.array([rk(i^j) for i,j in pairs]); m1=cls==1; m2=cls==2
n1=int(m1.sum()); n2=int(m2.sum())

def laminar(fam):
    for a,b in itertools.combinations(fam,2):
        if not (a<=b or b<=a or a.isdisjoint(b)): return False
    return True

def sigma(fam):
    S=np.zeros((len(fam),len(pairs)))
    for a,node in enumerate(fam):
        for b,(i,j) in enumerate(pairs):
            S[a,b]=1.0 if ((i in node)!=(j in node)) else 0.0
    return S

def best_w(S,iters=150):
    if len(S)==0: return 0.0,None
    A=S[:,m1]; B=S[:,m2]; G1=A@A.T; G2=B@B.T
    best=0.0; bw=None
    for st in range(2):
        w=np.ones(S.shape[0]) if st==0 else np.random.rand(S.shape[0])+0.05
        for _ in range(iters):
            try: nw=np.linalg.solve(G1+1e-10*np.eye(len(w)),G2@w)
            except np.linalg.LinAlgError: break
            nw=np.maximum(nw,0)
            if nw.max()<=0: break
            nw/=nw.max()
            r=float(nw@G2@nw/(nw@G1@nw))
            if r>best: best,bw=r,nw.copy()
            if np.linalg.norm(nw-w)<1e-12: break
            w=nw
    return best*(n1/n2), bw

def star_family():
    legf={}
    for x in pts:
        if rk(x)!=1: continue
        a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
        legf[x]=(a,c) if (a,c)!=(0,0) else (b,d)
    fam=[]
    for v in sorted(set(legf.values())):
        fam.append(frozenset(x for x in pts if legf.get(x)==v))
    return fam

def random_move(fam,rng):
    fam=list(fam); m=rng.integers(0,3)
    if m==0 or len(fam)==0:                       # split an existing set or the whole space
        target=random.choice(fam) if (fam and random.random()<0.6) else frozenset(pts)
        if len(target)<2: return None
        els=list(target); random.shuffle(els)
        k=random.randint(1,len(els)-1)
        A=frozenset(els[:k]); B=frozenset(els[k:])
        new=[s for s in fam if s!=target]+[A,B]
    elif m==1:                                     # drop a split
        fam.pop(random.randrange(len(fam))); new=fam
    else:                                          # move an element between blocks
        target=random.choice(fam)
        outside=[z for z in pts if z not in target]
        if not outside: return None
        x=random.choice(outside)
        # grow target to include x, if laminar
        cand=frozenset(set(target)|{x})
        new=[s for s in fam if s!=target]+[cand]
    return new if new and laminar(new) else None

rng=np.random.default_rng(1); random.seed(1)
bestALL=(0,None,None)
for restart in range(8):
    fam=star_family()
    S=sigma(fam); cur,w=best_w(S)
    if restart>0:
        for _ in range(restart*3):
            f2=random_move(fam,rng)
            if f2: fam=f2
        S=sigma(fam); cur,w=best_w(S)
    for it in range(900):
        f2=random_move(fam,rng)
        if not f2: continue
        S2=sigma(f2); r2,w2=best_w(S2)
        if r2>=cur-1e-12:
            fam,S,cur,w=f2,S2,r2,w2
            if cur>bestALL[0]:
                bestALL=(cur,list(fam),w); print("  restart %d it %3d  R=%.12f"%(restart,it,cur),flush=True)
print("BEST over hill-climb: %.12f   5/3=%.12f"%(bestALL[0],5/3))
if bestALL[1]:
    for node,wt in sorted(zip(bestALL[1],bestALL[2]),key=lambda z:-z[1]):
        if wt>1e-8: print("   %-50s w=%.6f"%(sorted(node),wt))
