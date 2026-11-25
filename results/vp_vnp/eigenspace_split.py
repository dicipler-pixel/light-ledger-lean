"""The eigenspace split of Q: the sharpest form of the tree bound.

STATUS: identity verified numerically (including at the star, where Q = 0 so it is checked
in the only way that can catch an error); the ratio 21/2 is attained by the star exactly. For M = 2WK - K o K and the characters chi_M,
   <L, M> = 0*E0 + 8*E9 + 84*E6,  hence  Q = (1/8)<L,M> = E9 + (21/2) E6,
where E9, E6 are the traces of M on the nine rank-1 and six rank-2 character directions:
   E_dir = sum over that class of (1/16) sum_{x,y} M_xy chi(x)chi(y).
So the conjecture is  E9 >= (21/2) |E6|  when E6 < 0, and the star sits exactly at equality:
E9 = 94.5, E6 = -9, ratio 10.5 = 21/2, and Q = 94.5 - 94.5 = 0.

The content is now a ratio between two character energies of the kernel matrix: the nine rank-1
directions enter with weight 1, the six rank-2 directions with weight -21/2. Equivalently, the
tree bound says a laminar kernel can have at most 1/10.5 as much rank-2 character energy as
rank-1 character energy. Everything else - cuts, rectangles, coarea, the pendant step - is a way
of trying to prove that one ratio."""
import itertools, random
import numpy as np
def rk(x):
    a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
    if x==0: return 0
    return 2 if (a*d-b*c)%2 else 1
C=np.zeros((16,16))
for x in range(16):
    for y in range(16):
        if x!=y: C[x,y]=10 if rk(x^y)==1 else (-9 if rk(x^y)==2 else 0)
L=36*np.eye(16)-C
def chi(M,x): return (-1)**(bin(M&x).count("1"))
def kernel(fam,w):
    W=sum(w); K=np.zeros((16,16))
    for S,wt in zip(fam,w):
        sig=np.array([-1.0 if x in S else 1.0 for x in range(16)])
        K+=wt*np.outer(sig,sig)
    return W,K
def split(M):
    E0=E9=E6=0.0
    for Mx in range(16):
        ch=np.array([chi(Mx,x) for x in range(16)])
        proj=(1/16)*(ch@M@ch)
        if Mx==0: E0+=proj
        elif rk(Mx)==1: E9+=proj
        else: E6+=proj
    return E0,E9,E6
def Qof(W,K): return 0.125*(2*W*np.trace(L@K)-np.sum(L*(K*K)))
def lo(x):
    a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
    return (a,c) if (a,c)!=(0,0) else (b,d)
Lg={}
for x in range(16):
    if rk(x)==1: Lg.setdefault(lo(x),[]).append(x)
star=[set(v) for v in Lg.values()]
W,K=kernel(star,[1,1,1]); M=2*W*K-K*K
E0,E9,E6=split(M)
print("star: E0=%.6f E9=%.6f E6=%.6f"%(E0,E9,E6))
print("  E9 + (21/2) E6 = %.9f    Q = %.9f"%(E9+10.5*E6, Qof(W,K)))
print("  E9/|E6| = %.6f   (21/2 = 10.5)"%(E9/abs(E6)))
random.seed(11); rng=np.random.default_rng(11)
worst=1e9; bad=0
for t in range(40):
    clusters=[frozenset([i]) for i in range(16)]; fam=[]
    while len(clusters)>1:
        k=2 if len(clusters)==2 else random.choice([2,2,3])
        k=min(k,len(clusters)); idx=random.sample(range(len(clusters)),k)
        c=frozenset().union(*[clusters[i] for i in idx]); fam.append(set(c))
        clusters=[x for i,x in enumerate(clusters) if i not in idx]+[c]
    w=(rng.random(len(fam))+0.1).tolist()
    W,K=kernel(fam,w); M=2*W*K-K*K
    E0,E9,E6=split(M)
    q1=E9+10.5*E6; q2=Qof(W,K)
    if abs(q1-q2)>1e-8*max(1,abs(q2)): bad+=1; print("  MISMATCH",q1,q2)
    if E6<0: worst=min(worst,E9/abs(E6))
print("40 random families: identity mismatches %d ; min E9/|E6| over E6<0 = %.4f"%(bad,worst))
