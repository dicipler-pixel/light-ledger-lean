# SCRIPT: JACOBI_FORM
# Test of a closed form for the ratio counts behind S(h), via Gauss/Jacobi sums of F_{q^3}:
#   claim: T(rho) = H(sigma(rho)) exactly, where H(r) = #{x in F_{q^3} \ F_q : log x / log(1-x) = r (mod v)}
#   (log = discrete log in G = F_{q^3}*/F_q*, v = q^2+q+1 prime) and sigma is one of the six anharmonic maps.
# If true:  S(h) = sum over x in F_{q^3}\F_q of e(h * sigma(log x / log(1-x)) / v), a sum of q^3 - q terms.
# Why this would prove what it claims: chi(D) = G(chi)/q for the trace-zero Singer set, and a product of three
# Gauss sums with trivial total character is q^3 times a Jacobi sum J(chi^s, chi^t) = sum_x chi^s(x) chi^t(1-x);
# summing the Jacobi sums over the character family collapses to a count over x. The script checks the
# end result directly, with no use of the derivation.
import sys, numpy as np
def run(q):
    v=q*q+q+1
    # find cubic X^3 = c2 X^2 + c1 X + c0 over F_q (q prime) with X primitive in F_{q^3}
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
        # a,b tuples (a0,a1,a2) = a0 + a1 X + a2 X^2
        r=[0]*5
        for i in range(3):
            for j in range(3): r[i+j]+=a[i]*b[j]
        for d in (4,3):
            t=r[d]; r[d]=0
            # X^d = X^(d-3) * (c0 + c1 X + c2 X^2)
            r[d-3]+=t*c[0]; r[d-2]+=t*c[1]; r[d-1]+=t*c[2]
        return tuple(x%q for x in r[:3])
    def pw(a,e,c):
        r=(1,0,0)
        while e:
            if e&1: r=mul(r,a,c)
            a=mul(a,a,c); e>>=1
        return r
    import itertools
    for c in itertools.product(range(1,q),range(q),range(q)):
        X=(0,1,0)
        if pw(X,N,c)!=(1,0,0): continue
        if all(pw(X,N//f,c)!=(1,0,0) for f in pf): break
    # log table for all nonzero elements
    idx={}; cur=(1,0,0); elems=[]
    for i in range(N):
        idx[cur]=i; elems.append(cur); cur=mul(cur,(0,1,0),c)
    # trace: Tr(1)=3, Tr(X)=c2, Tr(X^2)=c2^2+2c1
    tr=lambda a:(3*a[0]+c[2]*a[1]+(c[2]*c[2]+2*c[1])*a[2])%q
    D=sorted(set(i%v for i,e in enumerate(elems) if tr(e)==0))
    assert len(D)==q+1
    Ds=np.array(D)
    inv=[0]+[pow(i,v-2,v) for i in range(1,v)]
    T=np.zeros(v,np.int64)
    for d1 in D:
        e=[(d-d1)%v for d in D if d!=d1]
        for e2 in e:
            for e3 in e:
                if e3!=e2: T[e3*inv[e2]%v]+=1
    H=np.zeros(v,np.int64)
    for x in elems:
        if x[1]==0 and x[2]==0: continue   # x in F_q
        y=((1-x[0])%q,(-x[1])%q,(-x[2])%q)
        lx=idx[x]%v; ly=idx[y]%v
        H[lx*inv[ly]%v]+=1
    maps={'r':lambda r:r,'1/r':lambda r:inv[r] if r else 0,'1-r':lambda r:(1-r)%v,'1/(1-r)':lambda r:inv[(1-r)%v] if (1-r)%v else 0,
          '(r-1)/r':lambda r:((r-1)*inv[r])%v if r else 0,'r/(r-1)':lambda r:(r*inv[(r-1)%v])%v if (r-1)%v else 0,
          '-r':lambda r:(-r)%v,'-1/r':lambda r:(-inv[r])%v if r else 0}
    res={}
    for name,f in maps.items():
        Hs=np.zeros(v,np.int64)
        for r in range(v): Hs[f(r)]+=H[r]
        res[name]=int(np.abs(Hs-T).sum())
    print('q=%d v=%d: sum T=%d sum H=%d; L1 distance |T - H o sigma| for each map sigma:'%(q,v,T.sum(),H.sum()),res)
    # direct check of the S(h) formula for the best map
    best=min(res,key=res.get)
    return best
for q in [int(a) for a in sys.argv[1:]]: run(q)
