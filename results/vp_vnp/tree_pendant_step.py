"""Push on a global proof: the pendant-edge induction.

Fix a matrix A and suppose A sits at distance l from a point p of a tree built on the other 15
matrices. Then, exactly,
        Q(l) := 10 S1(l) - 9 S2(l) = Q_0 + 2 T l + 36 l^2,
where Q_0 is the value with A collapsed onto p, T = sum_B w(A,B) d(p,B), w = +10 (rank 1) / -9
(rank 2), and the coefficient 36 = 10*9 - 9*6 because every matrix has 9 rank-1 and 6 rank-2 partners.
So Q(l) >= 0 for all l >= 0 iff Q_0 >= T^2/36 (when T < 0). This tests that sufficient condition
over random trees; if it holds, the induction would prove the bound one collapsed point at a time.

Does Q_0 - T^2/36 hold up?  And is Q_min = Q_0 - T^2/36 ever negative?
"""
import itertools, random, numpy as np
from fractions import Fraction as Fr
pts=list(range(16))
def rk(x):
    a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
    if x==0: return 0
    return 2 if (a*d-b*c)%2 else 1
pairs=list(itertools.combinations(pts,2))
def w(i,j):
    r=rk(i^j); return 10 if r==1 else (-9 if r==2 else 0)

def random_tree_metric(points, rng):
    """random hierarchical clustering -> tree metric (dict of dicts), nonneg weights"""
    clusters=[frozenset([i]) for i in points]; nodes=[]
    while len(clusters)>1:
        k=2 if len(clusters)==2 else int(rng.choice([2,2,3]))
        k=min(k,len(clusters))
        idx=rng.choice(len(clusters),size=k,replace=False)
        c=frozenset().union(*[clusters[i] for i in idx])
        nodes.append((c,float(rng.random())))
        clusters=[x for i,x in enumerate(clusters) if i not in idx]+[c]
    D={(i,j):0.0 for i in points for j in points}
    for (c,wt) in nodes:
        for i in points:
            for j in points:
                if (i in c)!=(j in c): D[(i,j)]+=wt
    return D

rng=np.random.default_rng(11)
worst_ratio=1e9; fails=0; n=6000
worstQ=1e9
for trial in range(n):
    A=15
    others=[i for i in range(16) if i!=A]
    pointset=rng.choice(others,size=int(rng.integers(6,16)),replace=False).tolist()
    D=random_tree_metric(pointset,rng)
    p=int(rng.choice(pointset))
    # rest sums over pairs not involving A
    S1r=S2r=0.0
    for i,j in itertools.combinations(others,2):
        if i in D and j in D:
            d=D[(i,j)]**2; r=rk(i^j)
            if r==1: S1r+=d
            elif r==2: S2r+=d
    Q0=10*S1r-9*S2r + sum(w(A,B)*D[(p,B)]**2 for B in pointset if B!=A)
    # pairs (A,B) with B not in pointset are not represented; to keep it exact use only pointset
    T=sum(w(A,B)*D[(p,B)] for B in pointset if B!=A)
    Qmin=Q0 - (T*T)/36.0
    if Qmin<worstQ: worstQ=Qmin
    if Qmin< -1e-9: fails+=1
print("trials:",n,"  min of (Q_0 - T^2/36) =",worstQ,"  failures:",fails)
