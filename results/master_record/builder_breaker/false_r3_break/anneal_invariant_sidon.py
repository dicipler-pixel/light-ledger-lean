# SCRIPT: ANNEAL_INVARIANT_SIDON
# Second sampler for a Sidon-conditioned symmetric baseline (round 3 tried random greedy only and reached 0.28-0.74 of k).
# Derived first: a Sidon set of size q+1 in Z_v (v = q^2+q+1) has (q+1)q = v-1 distinct nonzero differences, so it is a
# perfect difference set; every known cyclic one of these parameters is a Singer set, so at FULL size the
# Sidon-conditioned symmetric family is the image family itself (recognised: equivalence of cyclic planar difference
# sets to Singer sets is proved only for small orders). The question left is near-full size.
# Method: simulated annealing over unions of N full x2 orbits (q = 256, v = 65793, orbit length 24), energy = number of
# repeated differences (ordered pairs beyond the first at each residue), single-orbit swap moves, geometric cooling.
# Readings: least energy reached for N = 4, 6, 8, 10 (10 orbits = 240 marks = 0.93 k); whether a zero-energy set is
# contained in an image u*D' of the real Singer set (orbit-set containment).
import numpy as np, subprocess, math, sys
q=256; v=q*q+q+1; k=q+1; l=24
D=np.array(subprocess.run(['/home/claude/bb/false_r2/break_eye','S',str(q),'2','8','dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
seen=np.zeros(v,bool); orbs=[]; orb_of=np.full(v,-1)
for x in range(1,v):
    if seen[x]: continue
    o=[x]; seen[x]=True; y=2*x%v
    while y!=x: seen[y]=True; o.append(y); y=2*y%v
    if len(o)==l:
        for z in o: orb_of[z]=len(orbs)
        orbs.append(np.array(o,dtype=np.int64))
nf=len(orbs)
# images of D' as orbit sets (only full-orbit parts)
g=np.gcd(np.arange(v),v); su=np.zeros(v,bool); img_sets=[]
for u in range(1,v):
    if su[u] or g[u]!=1: continue
    w=u
    for j in range(l): su[w]=True; su[v-w]=True; w=2*w%v
    X=(u*D)%v; ids=set(int(orb_of[z]) for z in X if orb_of[z]>=0); img_sets.append(ids)
def energy_full(cnt): return int(np.maximum(cnt-1,0).sum())
def diffs(A,B): return ((A[:,None]-B[None,:])%v).ravel()
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
for N in (4,6,8,10):
    best_overall=None
    for restart in range(3):
        cur=list(rng.choice(nf,N,replace=False)); S=np.concatenate([orbs[i] for i in cur])
        cnt=np.zeros(v,np.int64); d=diffs(S,S); d=d[d!=0]; np.add.at(cnt,d,1); E=energy_full(cnt)
        T0=3.0; steps=4000
        for st in range(steps):
            T=T0*(0.002/T0)**(st/steps)
            i=rng.integers(N); new=int(rng.integers(nf))
            if new in cur: continue
            old=cur[i]; rest=np.concatenate([orbs[j] for jj,j in enumerate(cur) if jj!=i])
            O=orbs[old]; Nw=orbs[new]
            rem=np.concatenate([diffs(O,rest),diffs(rest,O),diffs(O,O)]); rem=rem[rem!=0]
            add=np.concatenate([diffs(Nw,rest),diffs(rest,Nw),diffs(Nw,Nw)]); add=add[add!=0]
            c2=cnt.copy(); np.subtract.at(c2,rem,1); np.add.at(c2,add,1); E2=energy_full(c2)
            if E2<=E or rng.random()<math.exp(-(E2-E)/T):
                cur[i]=new; cnt=c2; E=E2
                if E==0: break
        inimg=any(set(cur)<=s for s in img_sets) if E==0 else None
        if best_overall is None or E<best_overall[0]: best_overall=(E,inimg)
        print("N=%d orbits (%d marks, %.2f k) restart %d: least energy %d%s"%(N,N*l,N*l/k,restart,E,("; contained in a Singer image: %s"%inimg) if E==0 else ""),flush=True)
