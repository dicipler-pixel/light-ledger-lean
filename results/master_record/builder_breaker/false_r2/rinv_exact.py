# SCRIPT: RINV_EXACT
# Repair of the round-1 random symmetric baseline. Round 1 built random unions of x2 orbits whose size could differ
# from k by up to half an orbit (ord_v(2)/2 = 3m/2 marks) while the excess was computed with k: the best-excess image is
# then biased toward sets with fewer marks. Here every random x2-invariant set has EXACTLY k marks: a random subset of the
# short orbits (size < ord) is drawn until the remainder is a multiple of ord, then that many full orbits are drawn.
# Readings over as many images as the real family has (q = 2^m Singer / Bose): largest gap ratio, E0, E*, inside gain,
# fixed-point gap mean. The short orbits used are a uniformly chosen subset of at most three short orbits that fixes the
# residue (a first run including each short orbit with probability 1/2 overloaded the periodic points with marks).
# The real family is recomputed in the same code for a like-for-like check.
import numpy as np, subprocess, math, sys, json
MM=24
def profile(X,v):
    X=np.sort(X,axis=1); n=X.shape[1]; XX=np.concatenate([X,X+v],axis=1)
    L=np.stack([ (XX[:,m+1:m+1+n]-XX[:,:n]).max(axis=1)-1 for m in range(MM+1)],axis=1)
    G0=(X[:,0]+v-X[:,-1])
    return L,G0
def summarize(L,G0,v,k,label):
    Lmax=L.max(axis=0); E=[k-m-math.sqrt(v-Lmax[m]) for m in range(MM+1)]
    mu=v/k; Es=max(E); ms=int(np.argmax(E))
    return dict(label=label,Gratio=(Lmax[0]+1)/(mu*math.log(k)),E0=E[0],Estar=Es,mstar=ms,inside_gain=Es-E[0],G0_mean=float(G0.mean()/mu))
rng=np.random.default_rng(3)
for spec in sys.argv[1:]:
    fam,q=spec[0],int(spec[1:]); m=int(round(math.log2(q)))
    v=q*q+q+1 if fam=='S' else q*q-1
    D=np.array(subprocess.run(['./break_eye',fam,str(q),'2',str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64); k=len(D)
    ordp=1; t=2%v
    while t!=1: t=t*2%v; ordp+=1
    # orbits of x2 on Z_v minus 0
    seen=np.zeros(v,bool); full=[]; short=[]
    for a in range(1,v):
        if seen[a]: continue
        o=[a]; seen[a]=True; w=2*a%v
        while w!=a: o.append(w); seen[w]=True; w=2*w%v
        (full if len(o)==ordp else short).append(o)
    full=np.array(full,dtype=np.int64); nf=len(full)
    # the short-orbit subsets used: every subset of at most 3 short orbits whose total size makes k - total a multiple of ord
    import itertools
    combos=[c for r in range(0,4) for c in itertools.combinations(range(len(short)),r) if (k-sum(len(short[i]) for i in c))%ordp==0 and sum(len(short[i]) for i in c)<=k]
    assert combos, 'no short-orbit subset fixes the residue'
    # images of the real set: units modulo <2> and -1
    us=[]; seen[:]=False
    for u in range(1,v):
        if seen[u] or math.gcd(u,v)!=1: continue
        w=u
        for j in range(ordp): seen[w]=True; seen[v-w]=True; w=w*2%v
        us.append(u)
    M=len(us); us=np.array(us,dtype=np.int64)
    Ls=[];G0s=[]
    for s in range(0,M,2000):
        L,G0=profile((us[s:s+2000,None]*D[None,:])%v,v); Ls.append(L); G0s.append(G0)
    real=summarize(np.concatenate(Ls),np.concatenate(G0s),v,k,'real')
    Ls=[];G0s=[]; fails=0; made=0
    while made<M:
        B=min(2000,M-made); sets=[]
        while len(sets)<B:
            pick=[short[i] for i in combos[rng.integers(len(combos))]]; ssz=sum(len(o) for o in pick)
            r=(k-ssz)//ordp; idx=rng.choice(nf,r,replace=False) if nf<200000 else np.unique(rng.integers(0,nf,r+50))[:r]
            X=np.concatenate([full[idx].ravel()]+[np.array(o,dtype=np.int64) for o in pick]) if pick else full[idx].ravel()
            assert len(X)==k; sets.append(X)
        L,G0=profile(np.array(sets),v); Ls.append(L); G0s.append(G0); made+=B
    rinv=summarize(np.concatenate(Ls),np.concatenate(G0s),v,k,'rinv_exact')
    print(json.dumps(dict(fam=fam,q=q,images=M,short_orbits=[len(o) for o in short],real={a:(round(b,3) if isinstance(b,float) else b) for a,b in real.items()},
                          rinv={a:(round(b,3) if isinstance(b,float) else b) for a,b in rinv.items()})),flush=True)
