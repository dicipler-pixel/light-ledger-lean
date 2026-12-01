# SCRIPT: THEOREM_CONSTANTS
# Independent line-by-line check of the round-4 third-rung theorem's lattice count and of the Jacobi modulus.
# (A) N2 = #{(x,y,x',y') nonzero in (-L,L)^4 : x y' = x' y (mod v)} computed by histogram of y/x mod v,
#     split exactly into j = 0 (x y' - x' y = 0 over the integers) and j != 0, against the two bounds
#     16 L^2 (ln L + 1)  and  60.64 J L^2,  J = floor(2 L^2 / v); including large t (J up to several hundred)
#     and L near v/2 (the theorem's stated range), where the j != 0 part dominates.
# (B) Jacobi sums J(chi^s, chi^t) = sum_y chi^s(y) chi^t(1-y) over F_{q^3}, chi trivial on F_q*, of order v:
#     modulus must be exactly q^(3/2) whenever s, t, s+t are nonzero mod v.
import numpy as np, math, itertools, sys
def N2_split(v,L):
    xs=np.arange(-(L-1),L); xs=xs[xs!=0]
    inv=np.array([0]+[pow(i,v-2,v) for i in range(1,v)],dtype=np.int64)
    X,Y=np.meshgrid(xs,xs,indexing='ij'); X=X.ravel(); Y=Y.ravel()
    rho=(Y%v)*inv[X%v]%v
    N=np.bincount(rho,minlength=v).astype(np.int64); N2=int((N*N).sum())
    # j = 0 part: integer collinear pairs: count by primitive direction
    g=np.gcd(X,Y); a=X//g; b=Y//g
    # normalise direction up to sign
    sgn=np.where((a<0)|((a==0)&(b<0)),-1,1); a*=sgn; b*=sgn
    key=(a+L)*(4*L)+(b+2*L)
    c=np.bincount(key.astype(np.int64)); j0=int((c.astype(np.int64)**2).sum())
    return N2,j0
print("(A) lattice count")
for v in (17293,86143):
    for t in (1,2,4,8,16):
        k=int(round((math.isqrt(4*v-3)-1)/2))+1
        L=int(round(t*v/k))
        if L*(2*L)**2>6e8 or L>=v/2: continue
        N2,j0=N2_split(v,L); J=(2*L*L)//v
        b0=16*L*L*(math.log(L)+1); b1=60.64*J*L*L
        print("  v=%d t=%d L=%d J=%d: N2=%d ; j=0 part %d vs bound %.0f (ratio %.3f) ; j!=0 part %d vs bound %.0f (ratio %.3f) ; total ratio %.3f"%(v,t,L,J,N2,j0,b0,j0/b0,N2-j0,b1,(N2-j0)/b1 if b1 else float('nan'),N2/(b0+b1)))
# L close to v/2 at a small prime v
for v in (1723,3541):
    for frac in (0.25,0.4,0.49):
        L=int(frac*v); N2,j0=N2_split(v,L); J=(2*L*L)//v
        b0=16*L*L*(math.log(L)+1); b1=60.64*J*L*L
        print("  v=%d L=%d (%.2f v) J=%d: j=0 %d/%.0f ; j!=0 %d/%.0f ; total ratio %.3f"%(v,L,frac,J,j0,b0,N2-j0,b1,N2/(b0+b1)))
print("(B) Jacobi moduli")
def field(q):
    N=q**3-1
    def fac(n):
        f=set(); d=2
        while d*d<=n:
            while n%d==0: f.add(d); n//=d
            d+=1
        if n>1: f.add(n)
        return f
    pf=fac(N)
    def mul(a,b,c):
        r=[0]*5
        for i in range(3):
            for j in range(3): r[i+j]+=a[i]*b[j]
        for d in (4,3):
            t=r[d]; r[d]=0; r[d-3]+=t*c[0]; r[d-2]+=t*c[1]; r[d-1]+=t*c[2]
        return tuple(x%q for x in r[:3])
    def pw(a,e,c):
        r=(1,0,0)
        while e:
            if e&1: r=mul(r,a,c)
            a=mul(a,a,c); e>>=1
        return r
    for c in itertools.product(range(1,q),range(q),range(q)):
        if pw((0,1,0),N,c)==(1,0,0) and all(pw((0,1,0),N//f,c)!=(1,0,0) for f in pf): break
    idx={}; cur=(1,0,0)
    for i in range(N): idx[cur]=i; cur=mul(cur,(0,1,0),c)
    return idx
rng=np.random.default_rng(0)
for q in (5,17):
    v=q*q+q+1; idx=field(q)
    els=list(idx)
    lg=np.array([idx[e]%v for e in els]); om=np.array([idx.get(((1-e[0])%q,(-e[1])%q,(-e[2])%q),-1) for e in els])
    ok=om>=0; lg1=np.where(ok,om%v,0)
    mods=[]
    for _ in range(40):
        s,t=[int(z) for z in rng.integers(1,v,2)]
        if (s+t)%v==0: continue
        Jv=np.exp(2j*np.pi*(s*lg[ok]+t*lg1[ok])/v).sum()
        mods.append(abs(Jv)/q**1.5)
    print("  q=%d: |J|/q^1.5 over %d random (s,t): min %.12f max %.12f"%(q,len(mods),min(mods),max(mods)))
