# SCRIPT: SHADOW_SCAN
# For many q: normalise the Singer set to its multiplier-fixed translate D' (p*D' = D'), then over all
# distinct images uD' count how often the image's largest gap contains/touches the fixed point 0,
# against the random-position expectation sum(gap/v); and whether the record (largest over images) gap
# touches 0. Vectorised version of MULTIPLIER_SHADOW.
import subprocess, sys, math, json
import numpy as np
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return (p,m) if t==1 else None
out=[]
for q in [int(a) for a in sys.argv[1:]]:
    p,m=pp(q); v=q*q+q+1; k=q+1
    D=np.array([int(z) for z in subprocess.run(['./singer_bubble_eye_d',str(q),str(p),str(m),'3','0','dump'],capture_output=True,text=True).stdout.split()],dtype=np.int64)
    Ds=set(D.tolist()); Dp=None
    pD=(p*D)%v
    # p*(D-c) = pD - pc ; want = D - c  <=>  pD - (p-1)c = D  (as sets)
    for c in range(v):
        if set(((pD-(p-1)*c)%v).tolist())==Ds: Dp=np.sort((D-c)%v); break
    assert Dp is not None and set(((p*Dp)%v).tolist())==set(Dp.tolist())
    ordp=1; t=p%v
    while t!=1: t=t*p%v; ordp+=1
    seen=np.zeros(v,bool); us=[]
    g=np.gcd(np.arange(v),v)
    for u in range(1,v):
        if seen[u] or g[u]!=1: continue
        w=u
        for j in range(ordp): seen[w]=True; seen[v-w]=True; w=w*p%v
        us.append(u)
    us=np.array(us,dtype=np.int64)
    hits=0; exp=0.0; rec=(0,None,None); B=2000
    for s in range(0,len(us),B):
        X=np.sort((us[s:s+B,None]*Dp[None,:])%v,axis=1)
        G=np.diff(np.concatenate([X,X[:,:1]+v],axis=1),axis=1)
        i=np.argmax(G,axis=1); gm=G[np.arange(len(i)),i]; a=X[np.arange(len(i)),i]; b=a+gm
        touch=(b>=v)|(a==0)
        hits+=int(touch.sum()); exp+=float((gm/v).sum())
        j=int(np.argmax(gm))
        if gm[j]>rec[0]: rec=(int(gm[j]),int(us[s+j]),bool(touch[j]))
    row=dict(q=q,p=p,m=m,images=len(us),hits=hits,expected=round(exp,1),enrich=round(hits/exp,2),record=rec[0],record_touches0=rec[2],zero_in_Dprime=bool(0 in Ds and False) or (0 in set(Dp.tolist())))
    out.append(row); print(json.dumps(row)); sys.stdout.flush()
