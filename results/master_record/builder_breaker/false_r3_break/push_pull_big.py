# SCRIPT: PUSH_PULL_BIG
# Breaker check of the round-3 push-pull claim (kappa_joint = 2-4 x kappa_marg, read on tens of images at s = 8).
# Written before the run: under the finite-orbit law P(a>s1, b>s2) = g(s1+s2) with ln g(y) = -c y - kappa (c y)^2,
# the joint/product ratio at a = b = s is exp(-2 kappa c^2 s^2). With the re-derived kappa = 1/(2N) (N = k/ord full
# orbits) this is 0.77 at s = 8 for Singer 2048. A coupling of its own ("the dual flow has its own term") needs the
# observed ratio clearly below the law's, beyond Poisson error, at q = 4096 too, and NOT in a symmetric null.
# Sets: real Singer and Bose (all images), and two symmetric nulls at the same modulus: rinv (random union of full
# x2 orbits, same size, not Sidon) and the exact hypergeometric orbit law itself (computed, not sampled).
# Output per set: counts n_a, n_b, n_ab at s = 4, 6, 8, 10, the ratio with a 95% Poisson interval on n_ab, and the
# law's ratio with kappa = 1/(2N).
import sys, subprocess, math, numpy as np
from math import lgamma
BE='/home/claude/bb/false_r2/break_eye'
def lC(a,b): return lgamma(a+1)-lgamma(b+1)-lgamma(a-b+1)
def pois_ci(n):
    # simple 95% interval for a Poisson count (Wilson-Hilferty style)
    if n==0: return 0.0,3.69
    lo=n*(1-1/(9*n)-1.96/(3*math.sqrt(n)))**3; hi=(n+1)*(1-1/(9*(n+1))+1.96/(3*math.sqrt(n+1)))**3
    return lo,hi
for spec in sys.argv[1:]:
    fam,q=spec[0],int(spec[1:]); m=int(round(math.log2(q))); p=2
    v=q*q+q+1 if fam=='S' else q*q-1
    D=np.array(subprocess.run([BE,fam,str(q),'2',str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    l=1; t=2%v
    while t!=1: t=t*2%v; l+=1
    seen=np.zeros(v,bool); full=[]
    for x in range(1,v):
        if seen[x]: continue
        o=[x]; seen[x]=True; y=2*x%v
        while y!=x: seen[y]=True; o.append(y); y=2*y%v
        if len(o)==l: full.append(o)
    nfull=len(full)
    g=np.gcd(np.arange(v,dtype=np.int64),v); su=np.zeros(v,bool); us=[]
    for u in range(1,v):
        if su[u] or g[u]!=1: continue
        w=u
        for j in range(l): su[w]=True; su[v-w]=True; w=2*w%v
        us.append(u)
    us=np.array(us,dtype=np.int64); c=0.5
    rng=np.random.default_rng(21); N=round(len(D)/l)
    sets=[('real',D),('rinv',np.concatenate([np.array(full[i],dtype=np.int64) for i in rng.choice(nfull,N,replace=False)]))]
    for lab,R in sets:
        n=len(R); mu=v/n; Nn=n/l; A=[];B=[]
        for s in range(0,len(us),2000):
            X=(us[s:s+2000,None]*R[None,:])%v; B.append(X.min(1)); A.append(v-X.max(1))
        a=np.concatenate(A)/mu; b=np.concatenate(B)/mu; M=len(a)
        gh=lambda y: math.exp(lC(nfull-c*y*mu,Nn)-lC(nfull,Nn))
        out=[]
        for s in (4,6,8,10):
            na=int((a>s).sum()); nb=int((b>s).sum()); nab=int(((a>s)&(b>s)).sum())
            exp_ab=na*nb/M
            lo,hi=pois_ci(nab)
            law=gh(2*s)/gh(s)**2
            out.append("s=%d n_ab=%d expected-if-independent %.1f ratio %.2f [%.2f,%.2f] law %.2f"%(s,nab,exp_ab,nab/exp_ab if exp_ab else float('nan'),lo/exp_ab if exp_ab else 0,hi/exp_ab if exp_ab else 0,law))
        print("%s %d %-4s M=%d n=%d N=%.1f | %s"%(fam,q,lab,M,n,Nn," | ".join(out)),flush=True)
