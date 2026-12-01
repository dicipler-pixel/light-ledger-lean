# SCRIPT: TAIL_LAW
# (version 3: the generic thinning R removes exactly the windows that cover a strong resonance point - the fixed point
#  and v/3, 2v/3 for p = 2, j v/(p-1) for odd p. Version 1 kept them and R was dominated by the fixed point;
#  version 2 dropped whole gaps holding any of 53-152 resonance points, which size-biases R downward.)
# A tail law for the fixed-point gap, built from the family's OWN generic empty-window thinning, with no
# parameter fitted on the fixed point; then a one-parameter version fitted on Singer 2048 only and tested on
# the other families. Also the push-pull (two-sided) joint tail.
# Model (conjecture under test): the two sides a, b of the fixed-point gap (in mean gaps) satisfy
#     P(a > s1, b > s2) = g(s1 + s2),   g(y) = exp(-c y) * R(c y),   c = (p-1)/p,
# where R(t) = P_real(window of t mean gaps empty) / P_hypergeometric(same) is the generic Sidon thinning of
# the same family, read at the same expected count c*y of free (p-prime) positions.
# Consequences: P(a + b > x) = g(x) - x g'(x);  joint/product at a = b = s:  R(2cs) / R(cs)^2.
import sys, subprocess, math, numpy as np
BE='/home/claude/bb/false_r2/break_eye'
def pp(q):
    for pr in range(2,q+1):
        if q%pr==0:
            m,t=0,q
            while t%pr==0: t//=pr; m+=1
            return pr,m
def family(spec):
    fam,q=spec[0],int(spec[1:]); p,m=pp(q)
    D=np.array(subprocess.run([BE,fam,str(q),str(p),str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    v=q*q+q+1 if fam=='S' else q*q-1; k=len(D)
    o=1; t=p%v
    while t!=1: t=t*p%v; o+=1
    seen=np.zeros(v,bool); g=np.gcd(np.arange(v,dtype=np.int64),v); us=[]
    for u in range(1,v):
        if seen[u] or g[u]!=1: continue
        w=u
        for j in range(o): seen[w]=True; seen[v-w]=True; w=w*p%v
        us.append(u)
    us=np.array(us,dtype=np.int64)
    # strong resonance points only: the fixed point 0 and the period-n points with n <= 2 (p = 2: v/3, 2v/3)
    # or n = 1 (p odd: j v/(p-1)); windows covering them are removed exactly (no size bias)
    RES=sorted(set([0.0]+([v/3,2*v/3] if p==2 else [j*v/(p-1) for j in range(1,p-1)])))
    RESG=[]
    hist=np.zeros(1,np.int64); A=[];B=[]
    for s in range(0,len(us),3000):
        X=np.sort((us[s:s+3000,None]*D[None,:])%v,axis=1)
        Xe=np.concatenate([X,X[:,:1]+v],axis=1); E=(np.diff(Xe,axis=1)-1).ravel()   # all empty runs
        lo=Xe[:,:-1]; hi=Xe[:,1:]
        for z in RES:   # record every gap that holds a strong resonance point, to remove the windows covering it
            for zz in (z, z+v):
                sel=(lo<zz)&(hi>zz)
                for l_,h_ in zip(lo[sel],hi[sel]): RESG.append((int(l_),int(h_),zz))
        h=np.bincount(E); 
        if len(h)>len(hist): hist=np.concatenate([hist,np.zeros(len(h)-len(hist),np.int64)])
        hist[:len(h)]+=h
        B.append(X[:,0]); A.append(v-X[:,-1])
    mu=v/k; M=len(us)
    # P_real(L) = sum_e hist[e]*(e-L+1)_+ / (M v)
    e=np.arange(len(hist)); 
    RG=np.array(RESG,dtype=float) if RESG else np.zeros((0,3))
    def P_real(L):
        sel=e>=L; tot=float((hist[sel]*(e[sel]-L+1)).sum())
        # subtract empty windows that cover a strong resonance point: a in [max(lo+1, z-L+1), min(z, hi-L)]
        if len(RG):
            a0=np.maximum(RG[:,0]+1,np.floor(RG[:,2])-L+1); a1=np.minimum(np.floor(RG[:,2]),RG[:,1]-L)
            tot-=float(np.clip(a1-a0+1,0,None).sum())
        return tot/(M*(v-len(RES)*L))
    def P_ref(L): return math.exp(math.lgamma(v-L+1)-math.lgamma(v-L-k+1)-math.lgamma(v+1)+math.lgamma(v-k+1))
    a=np.concatenate(A)/mu; b=np.concatenate(B)/mu
    return dict(fam=fam,q=q,p=p,v=v,k=k,mu=mu,M=M,a=a,b=b,P_real=P_real,P_ref=P_ref)
specs=sys.argv[1:]
F={s:family(s) for s in specs}
# generic thinning R(t) on a grid, per family
def Rcurve(f):
    ts=np.arange(0.5,40.01,0.5); R=[]
    for t in ts:
        L=int(round(t*f['mu'])); pr=f['P_real'](L); pf=f['P_ref'](L)
        R.append(pr/pf if pf>0 and pr>0 else np.nan)
    return ts,np.array(R)
def tail_pred(f,Rfun,x):
    c=(f['p']-1)/f['p']; h=1e-3
    gfun=lambda y: math.exp(-c*y)*Rfun(c*y)
    gp=(gfun(x+h)-gfun(x-h))/(2*h)
    return gfun(x)-x*gp
print("generic Sidon thinning R(t) = P_real(empty t-window)/P_hypergeometric, per family:")
RF={}
for s,f in F.items():
    ts,R=Rcurve(f); ok=~np.isnan(R)
    # smooth: fit log R = -kappa * t^2 + lambda * t on t <= 25 (least squares), used inside the model
    T=ts[ok&(ts<=25)]; Y=np.log(R[ok&(ts<=25)])
    Amat=np.vstack([T,T*T]).T; coef=np.linalg.lstsq(Amat,Y,rcond=None)[0]
    RF[s]=(lambda co: (lambda t: math.exp(co[0]*t+co[1]*t*t)))(coef)
    print("  %s: R(4)=%.3f R(8)=%.3f R(12)=%.3f R(16)=%.3f R(20)=%.3f ; smooth log R = %.4f t %+.5f t^2"%(s,*[R[list(ts).index(z)] if not np.isnan(R[list(ts).index(z)]) else float('nan') for z in (4,8,12,16,20)],coef[0],coef[1]))
print("\nfixed-point tail: observed / independence / parameter-free model (own-family R)")
for s,f in F.items():
    c=(f['p']-1)/f['p']; G=f['a']+f['b']; M=f['M']; row=[]
    for x in (8,12,16,20,24):
        obs=int((G>x).sum()); ind=M*(1+c*x)*math.exp(-c*x); mod=M*tail_pred(f,RF[s],x)
        row.append("x=%d %d/%.1f/%.1f"%(x,obs,ind,mod))
    print("  %s (M=%d): %s"%(s,M,"; ".join(row)))
    row=[]
    for sv in (4,6,8,10):
        pa=(f['a']>sv).mean(); pb=(f['b']>sv).mean(); pab=((f['a']>sv)&(f['b']>sv)).mean()
        row.append("s=%d obs %.2f model %.2f"%(sv,pab/(pa*pb) if pa*pb>0 else float('nan'),RF[s](2*c*sv)/RF[s](c*sv)**2))
    print("     push-pull joint/product: "+"; ".join(row))
# one-parameter version: R(t) = exp(-kappa t^2) with kappa fitted on the FIRST family's fixed-point tail only
s0=specs[0]; f0=F[s0]; G0=f0['a']+f0['b']
best=None
for kap in np.arange(0,0.01,0.00005):
    Rk=lambda t,kap=kap: math.exp(-kap*t*t); err=0
    for x in (8,12,16,20):
        obs=(G0>x).sum(); mod=f0['M']*tail_pred(f0,Rk,x); err+=(obs-mod)**2/max(mod,1)
    if best is None or err<best[0]: best=(err,kap)
kap=best[1]; Rk=lambda t: math.exp(-kap*t*t)
print("\none-parameter law fitted on %s only: R(t)=exp(-%.5f t^2); tested on the others:"%(s0,kap))
for s,f in F.items():
    G=f['a']+f['b']; row=[]
    for x in (8,12,16,20,24):
        row.append("x=%d %d/%.1f"%(x,int((G>x).sum()),f['M']*tail_pred(f,Rk,x)))
    print("  %s%s: %s"%(s," (fit)" if s==s0 else "","; ".join(row)))
