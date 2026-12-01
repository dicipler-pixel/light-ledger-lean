# SCRIPT: G0_TAILS
# Real fixed-point gap tail counts #(G0 > x), x = 8, 12, 16, 20, 24 mean gaps, over ALL dilate images, and the
# parameter-free orbit law (round-4 build, half-weight diagonal) for the same family and q.
# Law (derived): P(a > s1, b > s2) = C(n - F_d(s1, s2), N)/C(n, N), F_d = distinct doubling orbits meeting either window.
import sys, subprocess, math, numpy as np
from math import lgamma
BE='/home/claude/bb/false_r2/break_eye'
def lC(a,b): return lgamma(a+1)-lgamma(b+1)-lgamma(a-b+1)
XS=(8,12,16,20,24)
for spec in sys.argv[1:]:
    fam,q=spec[0],int(spec[1:]); m=int(round(math.log2(q))); v=q*q+q+1 if fam=='S' else q*q-1
    D=np.array(subprocess.run([BE,fam,str(q),'2',str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    k=len(D); mu=v/k; l=1; t=2%v
    while t!=1: t=t*2%v; l+=1
    n=(v-1)/l; N=k/l
    # law
    h=0.25; S=26.0; G=int(S/h)+1; W=int(S*mu)+1; pos=np.arange(1,W+1,dtype=np.int64)
    def reps(xs):
        r=xs.copy(); w=xs.copy()
        for j in range(l-1): w=(w*2)%v; r=np.minimum(r,w)
        return r
    rR=reps(pos); rL=reps((v-pos)%v); bins=np.minimum((pos/mu/h).astype(int),G-1)
    fR={}; fL={}
    for b_,r_ in zip(bins,rR): fR.setdefault(r_,b_)
    for b_,r_ in zip(bins,rL): fL.setdefault(r_,b_)
    H=np.zeros((G+1,G+1))
    for oo in set(fR)|set(fL): H[fL.get(oo,G),fR.get(oo,G)]+=1
    cum=H.cumsum(0).cumsum(1); Cn=np.zeros((G+1,G+1))
    for i in range(G+1):
        for j in range(G+1):
            Cn[i,j]=(cum[i-1,G] if i else 0)+(cum[G,j-1] if j else 0)-(cum[i-1,j-1] if i and j else 0)
    g=np.exp(np.vectorize(lambda f: lC(n-f,N)-lC(n,N))(Cn))
    pm=g[:-1,:-1]-g[1:,:-1]-g[:-1,1:]+g[1:,1:]; I,J=np.meshgrid(np.arange(G),np.arange(G),indexing='ij'); mid=(I+J+1)*h
    law=lambda x: float(pm[mid>x+1e-9].sum()+0.5*pm[np.abs(mid-x)<1e-9].sum())
    # real, all images
    seen=np.zeros(v,bool); gg=np.gcd(np.arange(v,dtype=np.int64),v); us=[]
    for u in range(1,v):
        if seen[u] or gg[u]!=1: continue
        w=u
        for j in range(l): seen[w]=True; seen[v-w]=True; w=2*w%v
        us.append(u)
    us=np.array(us,dtype=np.int64); M=len(us); Gs=[]
    for s in range(0,M,1000):
        X=(us[s:s+1000,None]*D[None,:])%v; Gs.append((X.min(1)+v-X.max(1))/mu)
    G0=np.concatenate(Gs)
    print("%s %d M=%d | real counts %s | orbit law expected %s"%(fam,q,M,[int((G0>x).sum()) for x in XS],[round(M*law(x),1) for x in XS]),flush=True)
