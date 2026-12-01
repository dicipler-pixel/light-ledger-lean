# SCRIPT: G0_TAIL
# Attack on the independence hypothesis behind the 2p/(p-1) law at the place it matters: the upper tail
# (the largest gap over all images lives in the tail, not the mean). For every distinct image u*D'
# (p-invariant translate), b = first positive mark, a = distance to the last mark below 0 (= v),
# G0 = a + b. Prediction under independence (p = 2): G0/mu ~ 2*Gamma(2), P(G0 > x mu) = (1 + x/2) e^{-x/2};
# for general p: (1 + (p-1)x/p) e^{-(p-1)x/p}. Also the joint tail P(a > s mu, b > s mu) against the product.
import sys, subprocess, math, numpy as np
BE='/home/claude/bb/false_r2/break_eye'
def pp(q):
    for pr in range(2,q+1):
        if q%pr==0:
            m,t=0,q
            while t%pr==0: t//=pr; m+=1
            return pr,m
for spec in sys.argv[1:]:
    fam,q=spec[0],int(spec[1:]); p,m=pp(q)
    D=np.array(subprocess.run([BE,fam,str(q),str(p),str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    v=q*q+q+1 if fam=='S' else q*q-1; k=len(D); mu=v/k
    if 0 in set(D.tolist()): print(spec,'0 in D prime: fixed point is a mark; skipped'); continue
    o=1; t=p%v
    while t!=1: t=t*p%v; o+=1
    seen=np.zeros(v,bool); g=np.gcd(np.arange(v,dtype=np.int64),v); us=[]
    for u in range(1,v):
        if seen[u] or g[u]!=1: continue
        w=u
        for j in range(o): seen[w]=True; seen[v-w]=True; w=w*p%v
        us.append(u)
    us=np.array(us,dtype=np.int64); A=[];B=[]
    for s in range(0,len(us),4000):
        X=(us[s:s+4000,None]*D[None,:])%v
        B.append(X.min(1)); A.append(v-X.max(1))
    a=np.concatenate(A)/mu; b=np.concatenate(B)/mu; G=a+b; M=len(G)
    c=(p-1)/p
    print("%s q=%d p=%d images M=%d: mean G0/mu %.3f (pred %.3f); mean a %.3f, b %.3f (pred %.3f each); corr(a,b) %+.4f"%(fam,q,p,M,G.mean(),2/c,a.mean(),b.mean(),1/c,np.corrcoef(a,b)[0,1]))
    row=[]
    for x in (4,8,12,16,20,24,28,32):
        obs=int((G>x).sum()); exp=M*(1+c*x)*math.exp(-c*x)
        row.append("x=%d obs %d exp %.1f"%(x,obs,exp))
    print("   tail of G0:", "; ".join(row))
    row=[]
    for s in (2,4,6,8):
        pa=(a>s).mean(); pb=(b>s).mean(); pab=((a>s)&(b>s)).mean()
        row.append("s=%d P(a,b>s)=%.2e vs product %.2e"%(s,pab,pa*pb))
    print("   joint tail:", "; ".join(row))
    xmax=G.max(); print("   max G0/mu = %.2f ; predicted typical max solves M(1+cx)e^{-cx}=1: x=%.2f"%(xmax, next(x/100 for x in range(100,10000) if M*(1+c*x/100)*math.exp(-c*x/100)<1)))
