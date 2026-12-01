# SCRIPT: ORBIT_TAIL_LAW
# Item 2: the corrected (hypergeometric) orbit law as the fixed-point tail law, parameter free, against the real
# sets and random doubling-orbit unions (rinv) with several seeds, both families.
# Law (derived, BUILD_FALSE_R4.md section 3.1): for a set made of N full x2 orbits drawn at random from the n orbits,
#   P(a > s1, b > s2) = C(n - F_d(s1,s2), N) / C(n, N),
# F_d(s1,s2) = number of DISTINCT orbits meeting the left window (-s1 mu, 0) or the right window (0, s2 mu) (returns
# and left/right sharing counted once). Nothing is fitted. From it: one-sided survival, the fixed-point gap tail
# P(a + b > x) (mixed differences on a grid of step 0.25 mean gaps) and the push-pull ratio g(s,s)/(g(s,0) g(0,s)).
# Readings, for the real set and each rinv seed (all images, both walls): the same three quantities, plus the exact
# wall law check O_b = min(b, 2 O_A) on the real set (dual flow: push 2 O_A, pull = the echo 2b).
import sys, subprocess, math, numpy as np
from math import lgamma
BE='/home/claude/bb/false_r2/break_eye'
def lC(a,b): return lgamma(a+1)-lgamma(b+1)-lgamma(a-b+1)
NSEED=int(sys.argv[1]); specs=[a for a in sys.argv[2:] if not a.startswith('--')]; LAWONLY='--law-only' in sys.argv
for spec in specs:
    fam,q=spec[0],int(spec[1:]); m=int(round(math.log2(q)))
    v=q*q+q+1 if fam=='S' else q*q-1
    D=np.array(subprocess.run([BE,fam,str(q),'2',str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    k=len(D); mu=v/k
    l=1; t=2%v
    while t!=1: t=t*2%v; l+=1
    n=(v-1)/l; N=k/l
    # ---- the law ----
    h=0.25; S=24.0; G=int(S/h)+1; W=int(S*mu)+1
    pos=np.arange(1,W+1,dtype=np.int64)
    def reps(xs):
        r=xs.copy(); w=xs.copy()
        for j in range(l-1):
            w=(w*2)%v; r=np.minimum(r,w)
        return r
    rR=reps(pos); rL=reps((v-pos)%v)
    binR=np.minimum((pos/mu/h).astype(int),G-1); binL=binR
    firstR={}; firstL={}
    for b_,r_ in zip(binR,rR):
        if r_ not in firstR: firstR[r_]=b_
    for b_,r_ in zip(binL,rL):
        if r_ not in firstL: firstL[r_]=b_
    allo=set(firstR)|set(firstL)
    H=np.zeros((G+1,G+1))   # index G means "never within S"
    for o in allo: H[firstL.get(o,G),firstR.get(o,G)]+=1
    # count of distinct orbits met by left prefix of i bins and right prefix of j bins (bins 0..i-1, 0..j-1)
    C=np.zeros((G+1,G+1)); cum=H.cumsum(0).cumsum(1)
    tot=H.sum()
    for i in range(G+1):
        for j in range(G+1):
            # orbits with firstL < i or firstR < j
            a_=cum[i-1,G] if i>0 else 0; b_=cum[G,j-1] if j>0 else 0; ab=cum[i-1,j-1] if (i>0 and j>0) else 0
            C[i,j]=a_+b_-ab
    g=np.exp(np.vectorize(lambda f: lC(n-f,N)-lC(n,N))(C))
    # g[i,j] = P(a > i h, b > j h); joint pmf on cells and tail of a+b
    pm=g[:-1,:-1]-g[1:,:-1]-g[:-1,1:]+g[1:,1:]
    I,Jg=np.meshgrid(np.arange(G),np.arange(G),indexing='ij'); mid=(I+Jg+1)*h
    def law_tail(x): return float(pm[mid>x+1e-9].sum()+0.5*pm[np.abs(mid-x)<1e-9].sum())   # half weight on the cells the line a+b = x cuts through their middle
    def law_one(y): return float(g[int(round(y/h)),0])
    def law_pp(s): i=int(round(s/h)); return float(g[i,i]/(g[i,0]*g[0,i]))
    if LAWONLY:
        M={'S2048':54498,'B2048':60016}[spec]
        print("%s %d M=%d LAW (half-weight diagonal): one-sided y=8,12: %.2e %.2e | G0 tail x=8,12,16,20 (expected counts): %.0f %.0f %.1f %.1f | push-pull s=6,8: %.3f %.3f"%(
            fam,q,M,law_one(8),law_one(12),M*law_tail(8),M*law_tail(12),M*law_tail(16),M*law_tail(20),law_pp(6),law_pp(8)),flush=True)
        continue
    # ---- data ----
    seen=np.zeros(v,bool); full=[]
    for x in range(1,v):
        if seen[x]: continue
        o=[x]; seen[x]=True; y=2*x%v
        while y!=x: seen[y]=True; o.append(y); y=2*y%v
        if len(o)==l: full.append(o)
    gg=np.gcd(np.arange(v,dtype=np.int64),v); su=np.zeros(v,bool); us=[]
    for u in range(1,v):
        if su[u] or gg[u]!=1: continue
        w=u
        for j in range(l): su[w]=True; su[v-w]=True; w=2*w%v
        us.append(u)
    us=np.array(us,dtype=np.int64); M=len(us)
    sets=[('real',D)]+[('rinv%d'%s,np.concatenate([np.array(full[i],dtype=np.int64) for i in np.random.default_rng(100+s).choice(len(full),int(round(N)),replace=False)])) for s in range(NSEED)]
    print("%s %d M=%d k=%d orbit length %d N=%.1f | LAW: one-sided y=8,12: %.2e %.2e | G0 tail x=8,12,16,20 (expected counts): %.0f %.0f %.1f %.1f | push-pull s=6,8: %.3f %.3f"%(
        fam,q,M,k,l,N,law_one(8),law_one(12),M*law_tail(8),M*law_tail(12),M*law_tail(16),M*law_tail(20),law_pp(6),law_pp(8)),flush=True)
    for lab,R in sets:
        A=[];B=[];viol=0;chk=0
        for s in range(0,len(us),2000):
            X=np.sort((us[s:s+2000,None]*R[None,:])%v,axis=1)
            bb=X[:,0]; aa=v-X[:,-1]; B.append(bb); A.append(aa)
            if lab=='real':
                Ob=X[:,1]-X[:,0]; Aw=(v+bb)//2
                idx=np.array([np.searchsorted(X[r],Aw[r],side='right') for r in range(len(X))])
                OA=np.where(idx<k,X[np.arange(len(X)),np.minimum(idx,k-1)]-Aw,X[:,0]+v-Aw)
                viol+=int((Ob!=np.minimum(bb,2*OA)).sum()); chk+=len(X)
        a=np.concatenate(A)/mu; b=np.concatenate(B)/mu; G0=a+b
        one=lambda y: ((a>y).mean()+(b>y).mean())/2
        pp=lambda s: ((a>s)&(b>s)).mean()/((a>s).mean()*(b>s).mean())
        print("   %-6s one-sided y=8,12: %.2e %.2e | G0 tail counts: %d %d %d %d | push-pull s=6,8: %.3f %.3f%s"%(
            lab,one(8),one(12),(G0>8).sum(),(G0>12).sum(),(G0>16).sum(),(G0>20).sum(),pp(6),pp(8),
            ("  | wall law O_b = min(b, 2 O_A): %d violations in %d right walls"%(viol,chk)) if lab=='real' else ""),flush=True)
