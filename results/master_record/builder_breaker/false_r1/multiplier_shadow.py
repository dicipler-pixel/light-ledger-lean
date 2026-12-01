# SCRIPT: MULTIPLIER_SHADOW
# Test of the "multiplier shadow" hypothesis for characteristic p: normalise the Singer set to the translate
# D' with p*D' = D' (exists because p is a multiplier and gcd(p-1, v) = 1 or handled by search), then for every
# distinct image uD' find where its largest gap sits relative to the fixed point 0 of the multiplier.
# Reading: fraction of images whose largest gap contains 0 (or touches it), against the random-position
# expectation (largest gap / v), and the same for the record image.
import subprocess, sys, math
import numpy as np
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return p,m
for q in [int(a) for a in sys.argv[1:]]:
    p,m=pp(q); v=q*q+q+1; k=q+1
    D=np.array([int(z) for z in subprocess.run(['./singer_bubble_eye_d',str(q),str(p),str(m),'3','0','dump'],capture_output=True,text=True).stdout.split()],dtype=np.int64)
    Ds=set(D.tolist())
    # find c with p*(D+c) = D+c  mod v
    found=None
    pD=np.sort((p*D)%v)
    for c in range(v):
        # p(D+c) = pD + pc ; need = D + c  -> pD + (p-1)c = D  as sets
        sh=(pD+(p-1)*c)%v
        if set(sh.tolist())==Ds: found=c; break
        if c>v: break
    if found is None: print(q,'no fixed translate'); continue
    Dp=np.sort((D-found)%v)   # D' = D - c' ... check below
    if set(((p*Dp)%v).tolist())!=set(Dp.tolist()):
        Dp=np.sort((D+found)%v)
    assert set(((p*Dp)%v).tolist())==set(Dp.tolist())
    contains0 = 0 in set(Dp.tolist())
    ordp=1; t=p%v
    while t!=1: t=t*p%v; ordp+=1
    seen=np.zeros(v,bool); hits=0; n=0; exp=0.0; rec=(0,None,None)
    for u in range(1,v):
        if seen[u] or math.gcd(u,v)!=1: continue
        w=u
        for j in range(ordp): seen[w]=True; seen[v-w]=True; w=w*p%v
        x=np.sort((u*Dp)%v); g=np.diff(np.concatenate([x,[x[0]+v]]))
        i=int(np.argmax(g)); a,b=int(x[i]),int(x[i]+g[i])   # gap from a to b (exclusive)
        z0 = (a < v <= b) or (a<=0<b) or (b>v and (b-v)>0 and a<v)  # gap wraps through 0 = v
        z0 = (b > v) or (a == 0) or (b % v == 0)
        hits+= int(z0); n+=1; exp+= g[i]/v
        if g[i]>rec[0]: rec=(int(g[i]),u,z0)
    print("q=%d p=%d: 0 in D' = %s; images=%d; largest gap of the image contains or touches the fixed point 0 in %d images (random-position expectation %.1f); record gap %d at u=%d touches 0: %s"%(q,p,contains0,n,hits,exp,rec[0],rec[1],rec[2]))
