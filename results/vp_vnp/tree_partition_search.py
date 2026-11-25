"""Disjoint split families (= stars): each of the 16 points either sits in one of k blocks or
in none (the centre). d(A,B) = sum of weights of blocks separating A and B.
R = (n1/n2) * (l'G2 l)/(l'G1 l); the max over ALL l is (n1/n2)*eig_max(G1^-1 G2), an upper
bound for the orthant. R_ub <= 5/3 rules the partition out with no search."""
import itertools, numpy as np, sys
pts=list(range(16))
def rk(x):
    a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
    if x==0: return 0
    return 2 if (a*d-b*c)%2 else 1
pairs=list(itertools.combinations(pts,2)); P=np.array(pairs)
cls=np.array([rk(i^j) for i,j in pairs]); m1=cls==1; m2=cls==2
n1=int(m1.sum()); n2=int(m2.sum())
rng=np.random.default_rng(11)
best=(0.0,None)
tot=0
for k in range(2,8):
    for trial in range(30000):
        lab=rng.integers(0,k+1,size=16)          # 0 = centre, 1..k = blocks
        blocks=[i for i in range(1,k+1) if (lab==i).any()]
        if len(blocks)<2: continue
        X=np.zeros((16,k+1)); X[np.arange(16),lab]=1
        X=X[:,blocks]
        D=(X[P[:,0]]!=X[P[:,1]]).astype(float)
        G1=D[m1].T@D[m1]; G2=D[m2].T@D[m2]
        tot+=1
        try:
            ev=np.linalg.eigvals(np.linalg.solve(G1+1e-12*np.eye(len(blocks)),G2))
            ub=float(np.max(ev.real))*(n1/n2)
        except np.linalg.LinAlgError:
            continue
        if ub>best[0]:
            # confirm on the orthant by projected iteration
            w=np.ones(len(blocks)); b=0.0
            for _ in range(300):
                try: nw=np.linalg.solve(G1+1e-12*np.eye(len(blocks)),G2@w)
                except np.linalg.LinAlgError: break
                nw=np.maximum(nw,0)
                if nw.max()<=0: break
                nw/=nw.max()
                b=max(b,float(nw@G2@nw/(nw@G1@nw)))
                if np.linalg.norm(nw-w)<1e-13: break
                w=nw
            R=b*(n1/n2)
            if R>best[0]:
                best=(R,(lab.copy(),R,ub)); print("k=%d trial %d  R=%.10f (upper bound %.10f)"%(k,trial,R,ub),flush=True)
print("partitions examined:",tot,"  best R =",best[0],"  5/3 =",5/3)
if best[1] is not None:
    lab=best[1][0]
    print("blocks:",{i:sorted(np.where(lab==i)[0].tolist()) for i in set(lab.tolist()) if i>0})
