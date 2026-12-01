# SCRIPT: GREEDY_INVARIANT_SIDON
# Can a Sidon-conditioned symmetric baseline of the right size be sampled? Random greedy: scan doubling orbits
# of Z_v (v = q^2+q+1, q = 2^m) in random order; add an orbit if the union stays Sidon (all differences
# distinct, including inside the orbit). Report the size reached against k = q+1 (the perfect difference set
# size), and against v^(1/3) and (v ln v)^(1/3) for scale. Repeated with 5 seeds per q.
import sys, math, numpy as np
for m in [int(z) for z in sys.argv[1:]]:
    q=2**m; v=q*q+q+1; k=q+1
    sizes=[]
    for seed in range(5):
        rng=np.random.default_rng(seed)
        seen=np.zeros(v,bool); orbits=[]
        for x in range(1,v):
            if seen[x]: continue
            o=[]; y=x
            while not seen[y]: seen[y]=True; o.append(y); y=2*y%v
            orbits.append(o)
        rng.shuffle(orbits)
        S=np.zeros(0,np.int64); used=np.zeros(v,bool)
        for o in orbits:
            o=np.array(o,dtype=np.int64)
            dn=((o[:,None]-o[None,:])%v)[~np.eye(len(o),dtype=bool)]
            if len(S): dx=np.concatenate([((o[:,None]-S[None,:])%v).ravel(),((S[:,None]-o[None,:])%v).ravel()])
            else: dx=np.zeros(0,np.int64)
            d=np.concatenate([dn,dx])
            if len(np.unique(d))!=len(d) or used[d].any(): continue
            used[d]=True; S=np.concatenate([S,o])
        sizes.append(len(S))
    print("q=2^%d v=%d k=%d: greedy invariant Sidon sizes %s ; mean/k = %.3f ; v^(1/3)=%.1f ; (v ln v)^(1/3)=%.1f"%(m,v,k,sizes,np.mean(sizes)/k,v**(1/3),(v*math.log(v))**(1/3)))
