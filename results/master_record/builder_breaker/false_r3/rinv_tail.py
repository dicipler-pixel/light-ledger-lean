# SCRIPT: RINV_TAIL
# Is the fixed-point tail thinning a Sidon effect or an orbit-union (symmetry) effect? At the Singer modulus
# v = q^2+q+1 for q = 2^m, build random unions of full doubling orbits with about k marks (no Sidon property),
# take ALL distinct dilate images, and read the tail of G0 and the push-pull ratio, as for the real Singer sets
# (S2048: 840 / 110 / 17 images above 12 / 16 / 20 mean gaps; independence 946 / 165 / 27).
import sys, math, numpy as np
for spec in sys.argv[1:]:
    m,seed=[int(z) for z in spec.split(':')]
    q=2**m; v=q*q+q+1; k=q+1; rng=np.random.default_rng(seed)
    seen=np.zeros(v,bool); full=[]
    for x in range(1,v):
        if seen[x]: continue
        o=[]; y=x
        while not seen[y]: seen[y]=True; o.append(y); y=2*y%v
        if len(o)==3*m: full.append(o)
    nob=round(k/(3*m)); pick=rng.choice(len(full),nob,replace=False)
    R=np.concatenate([np.array(full[i],dtype=np.int64) for i in pick]); n=len(R); mu=v/n
    g=np.gcd(np.arange(v,dtype=np.int64),v); su=np.zeros(v,bool); us=[]
    for u in range(1,v):
        if su[u] or g[u]!=1: continue
        w=u
        for j in range(3*m): su[w]=True; su[v-w]=True; w=2*w%v
        us.append(u)
    us=np.array(us,dtype=np.int64); A=[];B=[]
    for s in range(0,len(us),3000):
        X=(us[s:s+3000,None]*R[None,:])%v; B.append(X.min(1)); A.append(v-X.max(1))
    a=np.concatenate(A)/mu; b=np.concatenate(B)/mu; G=a+b; M=len(G)
    row=["x=%d %d/%.1f"%(x,(G>x).sum(),M*(1+x/2)*math.exp(-x/2)) for x in (8,12,16,20)]
    pr=[]
    for s in (4,6,8):
        pa=(a>s).mean(); pb=(b>s).mean(); pab=((a>s)&(b>s)).mean()
        pr.append("s=%d %.2f"%(s,pab/(pa*pb) if pa*pb>0 else float('nan')))
    print("rinv q=2^%d seed %d: %d orbits, n=%d, M=%d, mean G0 %.3f; tail obs/indep %s; push-pull %s"%(m,seed,nob,n,M,G.mean(),"; ".join(row),", ".join(pr)))
