"""THE FOLDING THEOREM — the general reduction of the tree bound to a sign choice.

Root a tree, put a sign s_e in {+-1} on each edge, and let p_x be the signed walk from the root.
Then, for every tree, every sign assignment, every nonnegative edge-length vector and every map of
the 16 matrices to vertices,

    Q = <p, L p> + 4 * sum over ACTIVE pairs {e,f} of G(S_e, S_f) w_e w_f,

where a pair of edges is ACTIVE exactly when
       the two splits are nested      and  s_e != s_f,   or
       the two splits are disjoint    and  s_e == s_f,
and there are no diagonal terms. Since L = 36I - C is positive semidefinite (spectrum 0, 8 x9,
84 x6), <p, L p> >= 0, so

    Q >= 0  whenever  sum over active {e,f} of G(S_e,S_f) w_e w_f  >= 0  on the orthant.

CONSEQUENCE. The tree bound reduces, for every tree, to a sign-selection statement: find signs that
make the active part of the Gram copositive. For 5 edges only 32 sign assignments exist, 16 modulo
global reversal. This is a sufficient condition; no sign choice is asserted to exist in general.

SPECIALISATIONS (all exact):
  * path: every pair is nested, so all signs equal makes every pair inactive and the correction
    vanishes - the path case is Q = <p,Lp> outright;
  * star: every pair is disjoint, so active means equal signs, which is the bipartition rule;
  * T with signs +,+,+,+,-: the only active pair is C-D, giving 4cd G(C,D); moving C to + gives
    active (A,C) and (B,C), giving 4c(a G(A,C) + b G(B,C)) - the two identities that closed it.

Stated and proved by a swarm member (direction d1 of run smwx4tgh4); verified independently here on
200 random cases for each of 4, 5, 6 and 7 vertex trees to 1e-15. An earlier draft of this lemma
with a sign free on EVERY edge is FALSE - see folding_lemma.py, which exhibits the failure.

Original test script follows. Q = <p,Lp> + 4 sum_{ACTIVE} G(S_e,S_f) w_e w_f, where
   nested splits are active iff s_e != s_f, and incomparable (disjoint) splits active iff s_e = s_f,
   with p_x = signed walk from the root and NO diagonal terms.
Test on random trees of 4..7 vertices, 16 points mapped randomly, random weights and signs."""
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
def random_tree(nv, rng):
    par=[-1]+[int(rng.integers(0,v)) for v in range(1,nv)]
    w=[0.0]+[float(rng.random()*2+0.2) for v in range(1,nv)]
    return par,w
def run(nv, rng, trials=200):
    worst=0.0
    for _ in range(trials):
        par,w=random_tree(nv,rng)
        s=[0]+[1 if rng.random()<0.5 else -1 for v in range(1,nv)]
        lab=[int(rng.integers(0,nv)) for _ in range(16)]
        # depth and signed walk from root
        def walk(v,signfree=False):
            acc=0.0; x=v
            while par[x]!=-1:
                acc+= (1 if signfree else s[x])*w[x]; x=par[x]
            return acc
        depth=[walk(v,True) for v in range(nv)]
        pos=[walk(v) for v in range(nv)]
        # subtree masks
        sub=[]
        for v in range(nv):
            m=0
            for i in range(16):
                x=lab[i]
                while x!=-1 and x!=v: x=par[x]
                if x==v: m|=1<<i
            sub.append(m)
        # tree distances and Q
        def d_tree(i,j):
            x,y=lab[i],lab[j]
            ax=[]; t=x
            while t!=-1: ax.append(t); t=par[t]
            ay=[]; t=y
            while t!=-1: ay.append(t); t=par[t]
            u=next(a for a in ax if a in set(ay))
            return depth[x]+depth[y]-2*depth[u]
        Q=sum(C[i,j]*d_tree(i,j)**2 for i in range(16) for j in range(i+1,16))
        Lp=sum(C[i,j]*(pos[lab[i]]-pos[lab[j]])**2 for i in range(16) for j in range(i+1,16))
        corr=0.0
        edges=[v for v in range(nv) if par[v]!=-1]
        for a in range(len(edges)):
            for b in range(a+1,len(edges)):
                e,f=edges[a],edges[b]
                Se,Sf=sub[e],sub[f]
                # nested or disjoint
                nested = (Se & Sf)==Se or (Se & Sf)==Sf
                if Se==0 or Sf==0: continue
                g=0
                for i in range(16):
                    for j in range(i+1,16):
                        inS_e = (Se>>i)&1 != (Se>>j)&1
                        inS_f = (Sf>>i)&1 != (Sf>>j)&1
                        if inS_e and inS_f: g+=C[i,j]
                active = (s[e]!=s[f]) if nested else (s[e]==s[f])
                if active: corr+=4*g*w[e]*w[f]
        if abs(Q)>1e-9:
            worst=max(worst,abs(Q-(Lp+corr))/max(1.0,abs(Q)))
    return worst
rng=np.random.default_rng(3)
print("test of m7's identity  Q = <p,Lp> + 4 sum_active G(S_e,S_f) w_e w_f")
for nv in (4,5,6,7):
    print("   %d-vertex trees: worst relative error over 200 random cases = %.2e"%(nv,run(nv,rng)))
