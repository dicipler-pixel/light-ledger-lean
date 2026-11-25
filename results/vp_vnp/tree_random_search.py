"""Random laminar-family (tree-metric) search for R > 5/3 on the 16 matrices.
A tree metric = nonneg combination of the splits of a laminar family. We draw random
hierarchical clusterings, optimise the weights exactly (projected iteration on the pencil),
and record the best R. Any hit above 5/3 is a candidate counterexample."""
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

def splits_of_random_tree(rng):
    clusters=[frozenset([i]) for i in range(16)]
    out=[]
    while len(clusters)>1:
        k=rng.choice([2,2,2,3],p=[0.4,0.3,0.2,0.1]) if len(clusters)>=3 else 2
        k=min(k,len(clusters))
        idx=rng.choice(len(clusters),size=k,replace=False)
        c=frozenset().union(*[clusters[i] for i in idx])
        out.append(c)
        clusters=[x for i,x in enumerate(clusters) if i not in idx]+[c]
    return out

def sigma(nodes):
    S=np.zeros((len(nodes),len(pairs)))
    for a,node in enumerate(nodes):
        for b,(i,j) in enumerate(pairs):
            S[a,b]=1.0 if ((i in node)!=(j in node)) else 0.0
    return S

def best_ratio(S,iters=200):
    A=S[:,m1]; B=S[:,m2]
    G1=A@A.T; G2=B@B.T
    best=0.0; bw=None
    for start in range(3):
        w=np.ones(S.shape[0]) if start==0 else np.random.rand(S.shape[0])+0.1
        for _ in range(iters):
            try: nw=np.linalg.solve(G1+1e-10*np.eye(len(w)), G2@w)
            except np.linalg.LinAlgError: break
            nw=np.maximum(nw,0)
            if nw.max()<=0: break
            nw/=nw.max()
            r=float(nw@G2@nw/(nw@G1@nw))
            if r>best: best,bw=r,nw.copy()
            if np.linalg.norm(nw-w)<1e-12: w=nw; break
            w=nw
    R=best*(n1/n2)   # R = (S2/n2)/(S1/n1) = (n1/n2)*(w'G2w/w'G1w)
    return R, bw

rng=np.random.default_rng(0)
random.seed(0)
bestALL=(0,None,None)
N=4000
for t in range(N):
    nodes=splits_of_random_tree(rng)
    S=sigma(nodes)
    R,w=best_ratio(S)
    if R>bestALL[0]:
        bestALL=(R,nodes,w)
        print("trial %5d  NEW BEST R = %.12f   (%d splits)"%(t,R,len(nodes)),flush=True)
print("best over %d random trees: R = %.12f    5/3 = %.12f"%(N,bestALL[0],5/3))
np.save(".scratch/vp/best_tree_nodes.npy", np.array([len(bestALL[1])]))
if bestALL[1] is not None:
    for node,wt in sorted(zip(bestALL[1],bestALL[2]), key=lambda z:-z[1]):
        if wt>1e-9: print("   split %-45s w=%.6f"%(sorted(node),wt))
