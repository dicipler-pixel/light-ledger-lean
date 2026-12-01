# SCRIPT: MATCHED_BASELINE
# Density-matched symmetric baselines at q = 2^10 (v = 1049601): one greedy 2-invariant Sidon set S_g (size n),
# and one random 2-invariant orbit union S_r of the same size n (not Sidon). Over all their distinct dilate images,
# the fixed-point gap G0 = a + b (mean gaps v/n) and its tail against the independence law (1 + x/2) e^{-x/2},
# plus the push-pull ratio P(a>s,b>s)/(P(a>s)P(b>s)). Question: is the tail thinning seen for the perfect
# difference sets a Sidon effect (then S_g shows it) or a near-perfection effect (then neither baseline does)?
import math, numpy as np
q=1024; v=q*q+q+1
rng=np.random.default_rng(1)
seen=np.zeros(v,bool); orbits=[]
for x in range(1,v):
    if seen[x]: continue
    o=[]; y=x
    while not seen[y]: seen[y]=True; o.append(y); y=2*y%v
    orbits.append(o)
order=rng.permutation(len(orbits))
S=np.zeros(0,np.int64); used=np.zeros(v,bool)
for i in order:
    o=np.array(orbits[i],dtype=np.int64)
    dn=((o[:,None]-o[None,:])%v)[~np.eye(len(o),dtype=bool)]
    dx=np.concatenate([((o[:,None]-S[None,:])%v).ravel(),((S[:,None]-o[None,:])%v).ravel()]) if len(S) else np.zeros(0,np.int64)
    d=np.concatenate([dn,dx])
    if len(np.unique(d))!=len(d) or used[d].any(): continue
    used[d]=True; S=np.concatenate([S,o])
n=len(S)
# random invariant union of exactly n marks from full orbits of length 30 (n is a multiple of 30 here, else trimmed by orbits)
full=[o for o in orbits if len(o)==30]
pick=rng.choice(len(full),n//30,replace=False); R=np.concatenate([np.array(full[i]) for i in pick])
def run(Sset,label):
    nn=len(Sset); mu=v/nn
    g=np.gcd(np.arange(v,dtype=np.int64),v); seenu=np.zeros(v,bool); us=[]
    for u in range(1,v):
        if seenu[u] or g[u]!=1: continue
        w=u
        for j in range(30): seenu[w]=True; seenu[v-w]=True; w=2*w%v
        us.append(u)
    us=np.array(us,dtype=np.int64); A=[];B=[]
    for s in range(0,len(us),5000):
        X=(us[s:s+5000,None]*Sset[None,:])%v; B.append(X.min(1)); A.append(v-X.max(1))
    a=np.concatenate(A)/mu; b=np.concatenate(B)/mu; G=a+b; M=len(G)
    row=["x=%d %d/%.1f"%(x,(G>x).sum(),M*(1+x/2)*math.exp(-x/2)) for x in (4,8,12,16)]
    pr=[]
    for s in (4,6,8):
        pa=(a>s).mean(); pb=(b>s).mean(); pab=((a>s)&(b>s)).mean()
        pr.append("s=%d %.2f"%(s,pab/(pa*pb) if pa*pb>0 else float('nan')))
    print("%s n=%d M=%d mean G0 %.3f (pred 4): tail obs/indep %s ; push-pull %s"%(label,nn,M,G.mean(),"; ".join(row),", ".join(pr)))
print("greedy invariant Sidon set of size",n,"(perfect difference set size would be",q+1,")")
run(S,"greedy Sidon (invariant)")
run(R,"random invariant union  ")
