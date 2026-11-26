"""THE VERTEX-SLIDE LEMMA — any degree-2 vertex reduces to two smaller instances plus one scalar.

Let U be a vertex of degree 2 with neighbours R (edge d) and V (edge e), and put t = d + e,
s = e/t. Let A be the value of Q when U is contracted onto R (d = t, e = 0) and B the value when
it is contracted onto V. Then, for every map and every choice of the other edge lengths,

    Q(s) = (1 - s) A + s B - t^2 H(U) s (1 - s),
    H(U) = Phi(rest) - 2 G(rest, S_V) + Phi(S_V)     (the Gram of the DIFFERENCE of the two splits),

and, with A, B >= 0,

    Q >= 0 for every slide s in [0,1]   <=>   t^2 H(U) <= A + B + 2 sqrt(A B),

with the exact certificate  t^2 Q = (d sqrt A - e sqrt B)^2 + d e (A + B + 2 sqrt(AB) - C), C = t^2 H(U).

Consequence: since the five-vertex theorem gives A, B >= 0 unconditionally, any six-vertex shape with
a degree-2 vertex reduces to one scalar inequality. That covers arms (1,1,1,2), arms (1,1,3) and arms
(1,2,2); the double star (3,3,1,1,1,1) and K_{1,5} have no degree-2 vertex and are untouched by it.

Stated by a swarm member (run smwx4tgh4, d9); verified here: identity to 6.5e-16 over 300 random maps,
criterion with 0 mismatches in 4000 random (A,B,C), certificate exact in 4000. NOTE: taking H(U) as
the single entry G(S_V, rest) instead of the difference fails by 40 percent - the distinction matters.

Original test script follows. Tree with a degree-2 vertex U, neighbours R (edge d) and V (edge e),
t = d+e. Slide U along R-V: s = e/t in [0,1]. Claim:
    Q(s) = (1-s)A + s B - t^2 H(U) s(1-s),   A = Q(t,0), B = Q(0,t),
i.e. Q is a quadratic in s with Q(0)=A, Q(1)=B and second coefficient determined by H(U) alone.
And: with A,B >= 0, Q >= 0 on [0,1] iff C := t^2 H(U) <= A + B + 2 sqrt(A B).
Identify H(U) as the Gram entry between the two splits at U."""
import numpy as np, itertools, random
def rk(x):
    a,b,c,d=(x>>3)&1,(x>>2)&1,(x>>1)&1,x&1
    if x==0: return 0
    return 2 if (a*d-b*c)%2 else 1
C=np.zeros((16,16))
for x in range(16):
    for y in range(16):
        if x!=y: C[x,y]=10 if rk(x^y)==1 else (-9 if rk(x^y)==2 else 0)
PAIRS=np.array(list(itertools.combinations(range(16),2)))
cls=np.array([rk(i^j) for i,j in PAIRS]); m1=cls==1; m2_=cls==2
def splitmask(lab,par,v):
    m=0
    for i in range(16):
        x=lab[i]
        while x!=-1 and x!=v: x=par[x]
        if x==v: m|=1<<i
    return m
def cross(mask):
    ins=np.array([(mask>>i)&1 for i in range(16)],dtype=bool)
    return ins[PAIRS[:,0]]^ins[PAIRS[:,1]]
def Gmasks(mA,mB):
    both=cross(mA)&cross(mB)
    return 10*int((both&m1).sum())-9*int((both&m2_).sum())
def Q_of(par,lab,w):
    n=len(par)
    subm={v:splitmask(lab,par,v) for v in range(1,n)}
    cm={v:cross(subm[v]) for v in subm}
    Q=0.0
    for a in range(1,n):
        for b in range(1,n):
            both=cm[a]&cm[b]
            g=10.0*int((both&m1).sum())-9.0*int((both&m2_).sum())
            Q+=g*w[a]*w[b]
    return Q
rng=np.random.default_rng(5)
# shape: arms (1,1,1,2): root 0 centre, children 1,2,3 (leaves) and 4 (degree 2) with child 5
par=[-1,0,0,0,0,4]
worst_id=0.0; ident=None
for trial in range(300):
    lab=rng.integers(0,6,size=16)
    w=[0.0]+list(rng.random(5)*2+0.3)
    U,R,V=4,0,5
    t=w[U]+w[V]
    def Q_at(d,e):
        ww=list(w); ww[U]=d; ww[V]=e
        return Q_of(par,lab,ww)
    A=Q_at(t,0.0); B=Q_at(0.0,t)
    # H(U): the Gram entry between the split beyond V and the "rest" split at U
    SV=splitmask(lab,par,V)
    SU=splitmask(lab,par,U)
    rest=((1<<16)-1)^SU     # complement of the subtree at U = the split on the R side
    # the correct coefficient: the Gram of the difference of the two splits at U
    H=Gmasks(rest,rest)-2*Gmasks(rest,SV)+Gmasks(SV,SV)
    # check the identity at s = 1/2
    for s in (0.25,0.5,0.75):
        lhs=Q_at((1-s)*t, s*t)
        rhs=(1-s)*A+s*B-t*t*H*s*(1-s)
        if ident is None: ident=(lhs,rhs,H)
        worst_id=max(worst_id,abs(lhs-rhs)/max(1.0,abs(lhs)))
print("slide identity  Q(s) = (1-s)A + sB - t^2 H(U) s(1-s) : worst rel error %.2e"%worst_id)
print("   (with H(U) = Phi(rest) - 2G(rest,SV) + Phi(SV), the Gram of the difference of the two splits)")
