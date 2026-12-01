# SCRIPT: RECORD_2048_CHECK
# The certified excess-17 record (h(4118064) >= 2046) is listed as Singer q=2048 with multiplier 1037324.
# Rebuild it: take our Singer set for q=2048, normalise to the doubling-fixed translate D' (2D' = D'),
# dilate by every unit in the multiplier class of 1037324 (u * 2^j, and -u), and look for an arc of
# length N=4118064 holding 2046 marks; report where the cut bubble sits relative to the fixed point 0.
import subprocess, numpy as np, math
q=2048; v=q*q+q+1; k=q+1; N=4118064
D=np.array([int(z) for z in subprocess.run(['./singer_bubble_eye_d','2048','2','11','3','0','dump'],capture_output=True,text=True).stdout.split()],dtype=np.int64)
Ds=set(D.tolist()); pD=(2*D)%v
c=next(c for c in range(v) if set(((pD-c)%v).tolist())==Ds)
Dp=np.sort((D-c)%v); assert set(((2*Dp)%v).tolist())==set(Dp.tolist())
print('fixed translate found; 0 in D\':', 0 in set(Dp.tolist()))
best=None
# the record's multiplier refers to THEIR Singer set; ours may differ by an automorphism (multiplier), so scan all images
ordp=33
seen=np.zeros(v,bool); g=np.gcd(np.arange(v,dtype=np.int64),v)
res=[]
for u in range(1,v):
    if seen[u] or g[u]!=1: continue
    w=u
    for j in range(ordp): seen[w]=True; seen[v-w]=True; w=w*2%v
    x=np.sort((u*Dp)%v); xx=np.concatenate([x,x+v])
    # arcs holding k-m marks for m=3: from mark i to mark i+(k-4): span = xx[i+k-4]-xx[i]+1
    span=xx[np.arange(k)+k-4]-xx[np.arange(k)]+1
    i=int(np.argmin(span))
    if span[i]<=N:
        lo,hi=int(xx[i]),int(xx[i+k-4])
        # the removed bubble is the complementary arc (hi, lo+v); does it contain 0 (= v)?
        res.append((int(span[i]),u,lo,hi, (hi< v < lo+v) or (hi<2*v<=lo+v)))
res.sort()
print('images whose best 2046-mark arc fits in length', N, ':', len(res))
for r in res[:5]: print('span %d at u=%d; kept arc [%d,%d]; removed bubble contains the fixed point 0: %s'%r)
