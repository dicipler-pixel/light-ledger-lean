# SCRIPT: WINDOW_EYE
# The measurement behind (*): P(N_L <= m) over ALL translates a and ALL distinct dilate images u (uniform, which is the
# (u, a) ensemble of (*)), for L = ceil(t v / k), computed exactly from the sorted marks of each image:
#   for the window [a, a+L), let x_i be its first mark; N <= m  iff  x_{i+m} >= a + L, so the qualifying a in
#   (x_{i-1}, x_i] form the interval (x_{i-1}, min(x_i, x_{i+m} - L)], of length max(0, min(x_i, x_{i+m}-L) - x_{i-1}).
# Also the same probability restricted to windows whose centre lies within R = 100 mean gaps of a strong doubling
# resonance (p = 2: the fixed point 0 and the period-2 points v/3, 2v/3; odd p: j v/(p-1)) - "near" - and the rest -
# "far". R = min(100 mean gaps, v / (4 * number of zones)) so zones never overlap.
# Sources: the real Singer (S) or Bose (B) set (break_eye dump, invariant translate), or ONE rinv of exactly k marks
# (random union of full doubling orbits plus short orbits fixing the size) with a seed: the dilate null.
# Prints one JSON line: t grid, m = 0, 1, 2: P_all, P_far, P_near, and hypergeometric / Poisson references.
import numpy as np, subprocess, sys, math, json, itertools
BE='/home/claude/bb/false_r2/break_eye'
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return p,m
fam,q,src=sys.argv[1],int(sys.argv[2]),sys.argv[3]; maximg=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
TS=[float(z) for z in (sys.argv[5].split(',') if len(sys.argv)>5 else '1,2,3,4,6,8,10,12,14,16'.split(','))]
p,mexp=pp(q); v=q*q+q+1 if fam=='S' else q*q-1
D=np.array(subprocess.run([BE,fam,str(q),str(p),str(mexp),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
k=len(D)
if src!='real':
    seed=int(src); rng=np.random.default_rng(1000+seed)
    seen=np.zeros(v,bool); O=[]
    for x in range(1,v):
        if seen[x]: continue
        o=[]; y=x
        while not seen[y]: seen[y]=True; o.append(y); y=y*p%v
        O.append(o)
    Lm=max(len(o) for o in O); full=[o for o in O if len(o)==Lm]; short=[o for o in O if len(o)<Lm]
    nf=k//Lm; rem=k-nf*Lm; sz=[len(o) for o in short]; found=()
    for r in range(4):
        c=next((cm for cm in itertools.combinations(range(len(short)),r) if sum(sz[i] for i in cm)==rem),None)
        if c is not None: found=c; break
    D=np.array([x for i in rng.choice(len(full),nf,replace=False) for x in full[i]]+[x for i in found for x in short[i]],dtype=np.int64)
k=len(D); mu=v/k
o=1; tt=p%v
while tt!=1: tt=tt*p%v; o+=1
seen=np.zeros(v,bool); g=np.gcd(np.arange(v,dtype=np.int64),v); us=[]
for u in range(1,v):
    if seen[u] or g[u]!=1: continue
    w=u
    for j in range(o): seen[w]=True; seen[v-w]=True; w=w*p%v
    us.append(u)
us=np.array(us,dtype=np.int64)
if len(us)>maximg: us=np.random.default_rng(7).choice(us,maximg,replace=False)
zones=[0.0,v/3,2*v/3] if p==2 else ([0.0]+[j*v/(p-1) for j in range(1,p-1)] if p<=13 else [0.0])  # for large p the
# multiplier scale p exceeds any window, so only the fixed point 0 is kept as a zone
R=min(100*mu,v/(4*len(zones)))
MS=(0,1,2)
acc={(t,m):[0.0,0.0] for t in TS for m in MS}   # all, near
for s in range(0,len(us),1500):
    X=np.sort((us[s:s+1500,None]*D[None,:])%v,axis=1).astype(np.int64)
    XX=np.concatenate([X-v,X,X+v],axis=1)   # index i in [k, 2k) is x_i
    i=np.arange(k,2*k)
    prev=XX[:,i-1]; cur=XX[:,i]
    for t in TS:
        L=math.ceil(t*v/k)
        for m in MS:
            hi=np.minimum(cur,XX[:,i+m]-L); lo=prev
            ln=np.clip(hi-lo,0,None).astype(np.float64)
            acc[(t,m)][0]+=ln.sum()
            # near: window centre a + L/2 within R of a zone point z (mod v): a in [z - L/2 - R, z - L/2 + R]
            for z in zones:
                for zz in (z-v,z,z+v):
                    A0=zz-L/2-R; A1=zz-L/2+R
                    inter=np.clip(np.minimum(hi,A1)-np.maximum(lo,A0),0,None)
                    acc[(t,m)][1]+=float(inter[ln>0].sum())
M=len(us); nearfrac=len(zones)*2*R/v
out=dict(fam=fam,q=q,src=src,k=k,v=v,images=M,near_fraction=nearfrac,rows=[])
for t in TS:
    L=math.ceil(t*v/k); tl=L*k/v
    hyp0=math.exp(math.lgamma(v-L+1)-math.lgamma(v-L-k+1)-math.lgamma(v+1)+math.lgamma(v-k+1))
    for m in MS:
        a,nr=acc[(t,m)]
        Pall=a/(M*v); Pnear=nr/(M*v*nearfrac); Pfar=(a-nr)/(M*v*(1-nearfrac))
        pois=sum(math.exp(-tl)*tl**j/math.factorial(j) for j in range(m+1))
        out['rows'].append(dict(t=t,m=m,P_all=Pall,P_far=Pfar,P_near=Pnear,poisson=pois,hyp_m0=hyp0 if m==0 else None))
print(json.dumps(out),flush=True)
