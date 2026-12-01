# SCRIPT: KAPPA_FIT
# One-parameter tail law per family: P(a > s1, b > s2) = exp(-c y - kappa (c y)^2), y = s1 + s2, c = (p-1)/p.
# kappa_marg is fitted on the tail of G0 = a + b (x = 8..20); kappa_joint on the push-pull ratio
# P(a>s, b>s)/(P(a>s)P(b>s)) = exp(-2 kappa c^2 s^2) at s = 4, 6, 8. If one kappa served both, the law would be
# a single Gaussian-thinned window; a larger kappa_joint means the two walls push against each other more
# strongly than a single window's thinning explains.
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
        X=(us[s:s+4000,None]*D[None,:])%v; B.append(X.min(1)); A.append(v-X.max(1))
    a=np.concatenate(A)/mu; b=np.concatenate(B)/mu; G=a+b; M=len(G); c=(p-1)/p
    def tail(kap,x):
        gf=lambda y: math.exp(-c*y-kap*(c*y)**2); h=1e-3
        return gf(x)-x*(gf(x+h)-gf(x-h))/(2*h)
    xs=[x for x in (8,10,12,14,16,18,20) if (G>x).sum()>=3]
    best=min(((sum(((G>x).sum()-M*tail(kp,x))**2/max(M*tail(kp,x),1) for x in xs)),kp) for kp in np.arange(0,0.05,0.0002))
    km=best[1]
    js=[];ks=[]
    for s in (4,6,8):
        pa=(a>s).mean(); pb=(b>s).mean(); pab=((a>s)&(b>s)).mean()
        if pab>0 and pa*pb>0:
            r=pab/(pa*pb); js.append("s=%d %.2f"%(s,r)); ks.append(-math.log(r)/(2*c*c*s*s))
    print("%s q=%d p=%d M=%d: kappa_marg=%.4f (x=%s) ; push-pull ratios %s ; kappa_joint per s = %s"%(fam,q,p,M,km,xs,", ".join(js),", ".join("%.4f"%z for z in ks)))
