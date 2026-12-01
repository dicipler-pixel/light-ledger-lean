# SCRIPT: ORBIT_COUNT_KAPPA
# Breaker check of the round-3 finite-orbit mechanism (kappa = ord_v(p)/(4k)).
# Derivation under test (written before the run): a p-invariant set made of N full orbits (length l = ord_v(p)), chosen
# at random among the n = (v-1)/l orbits, misses the F free (p-prime) positions of a window exactly when none of the
# F distinct orbits through them is chosen: P(empty) = C(n-F, N)/C(n, N) = exp(-lambda - lambda^2/(2N) - ...),
# lambda = F N / n = expected free hits. So the orbit-count term is kappa = 1/(2N) = l/(2k), not l/(4k).
# Kill condition for my derivation: the one-sided survival P(b > y) of random full-orbit unions (rinv, the exact object
# of the model) does not follow C(n-F,N)/C(n,N) with F = y mu (p-1)/p.
# Option --realonly: skip the rinv sets (used for the smaller families).
# Readings: for each set (real Singer/Bose, rinv at the same modulus), the one-sided survival of both walls
# (2 per image, all images) at y = 2..14 mean gaps, against exp(-c y) and the hypergeometric orbit law, and the
# fitted curvature kappa_1 from ln P(b>y) + c y = -kappa (c y)^2 (least squares over y in [3, 12]).
import sys, subprocess, math, numpy as np
from math import lgamma
BE='/home/claude/bb/false_r2/break_eye'
def pp(q):
    for pr in range(2,q+1):
        if q%pr==0:
            m,t=0,q
            while t%pr==0: t//=pr; m+=1
            return pr,m
def lC(a,b): return lgamma(a+1)-lgamma(b+1)-lgamma(a-b+1)
for spec in [a for a in sys.argv[1:] if not a.startswith("--")]:
    fam,q=spec[0],int(spec[1:]); p,mm=pp(q)
    v=q*q+q+1 if fam=='S' else q*q-1
    D=np.array(subprocess.run([BE,fam,str(q),str(p),str(mm),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    l=1; t=p%v
    while t!=1: t=t*p%v; l+=1
    # full orbits for rinv
    seen=np.zeros(v,bool); full=[]
    for x in range(1,v):
        if seen[x]: continue
        o=[]; y=x
        while not seen[y]: seen[y]=True; o.append(y); y=p*y%v
        if len(o)==l: full.append(o)
    nfull=len(full)
    g=np.gcd(np.arange(v,dtype=np.int64),v); su=np.zeros(v,bool); us=[]
    for u in range(1,v):
        if su[u] or g[u]!=1: continue
        w=u
        for j in range(l): su[w]=True; su[v-w]=True; w=p*w%v
        us.append(u)
    us=np.array(us,dtype=np.int64); c=(p-1)/p
    sets=[('real',D)]
    for seed in ((11,12,13) if len(sys.argv[0])>0 and "--realonly" not in sys.argv else ()):
        rng=np.random.default_rng(seed); N=round(len(D)/l); pick=rng.choice(nfull,N,replace=False)
        sets.append(('rinv%d'%seed,np.concatenate([np.array(full[i],dtype=np.int64) for i in pick])))
    for lab,R in sets:
        n=len(R); mu=v/n; N=n/l
        sides=[]
        for s in range(0,len(us),3000):
            X=(us[s:s+3000,None]*R[None,:])%v; sides.append(X.min(1)); sides.append(v-X.max(1))
        b=np.concatenate(sides)/mu; tot=len(b)
        ys=np.arange(2,15)
        emp=np.array([(b>y).mean() for y in ys])
        hyp=np.array([math.exp(lC(nfull-c*y*mu,N)-lC(nfull,N)) for y in ys])
        ind=np.exp(-c*ys)
        sel=(ys>=3)&(ys<=12)&(emp>0)
        X2=(c*ys[sel])**2; Yv=np.log(emp[sel])+c*ys[sel]; kap=-float((X2*Yv).sum()/(X2*X2).sum())
        kh=-float((X2*(np.log(hyp[sel])+c*ys[sel])).sum()/(X2*X2).sum())
        print("%s %d %-7s n=%d N=%.1f l=%d sides=%d | kappa_1 fit %.4f | hypergeometric kappa %.4f (1/(2N)=%.4f, l/(4k)=%.4f) | y=8: emp %.2e hyp %.2e indep %.2e | y=12: emp %.2e hyp %.2e indep %.2e"%(
            fam,q,lab,n,N,l,tot,kap,kh,1/(2*N),l/(4*n),emp[6],hyp[6],ind[6],emp[10],hyp[10],ind[10]),flush=True)
