# SCRIPT: KAPPA_PARAMETER_FREE
# Repaired finite-orbit law, parameter free (derived before the run):
#   a random union of N full x p orbits misses a window's free positions exactly when none of the DISTINCT orbits
#   through them is chosen. If the window (one side, length y mean gaps) holds F free positions lying on F_d distinct
#   orbits, P(empty) = C(n - F_d, N)/C(n, N) = exp(-lambda_d - lambda_d^2/(2N) - ...), lambda_d = c y F_d/F.
#   So kappa_eff = 1/(2N) (orbit count, without replacement) MINUS a return term from orbits that come back into the
#   window (F_d < F): the round-3 value ord/(4k) is neither term.
# This script measures F_d(y)/F(y) exactly (orbit representatives of every free position), builds g(y) from it, and
# fits kappa exactly as round 3 did on the G0 tail (x = 8..20, chi-square over kappa grid), plus the one-sided fit.
# Compared with the round-3 kappa_marg fitted on the real sets.
import math, numpy as np
from math import lgamma
def lC(a,b): return lgamma(a+1)-lgamma(b+1)-lgamma(a-b+1)
R3={'S2048':0.0044,'B2048':0.0050,'S1024':0.0108,'B1024':0.0074,'S512':0.0176,'B512':0.0168,'B729':0.0090,'S625':0.0108,'S343':0.0110}
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return p,m
for key in R3:
    fam,q=key[0],int(key[1:]); p,m=pp(q)
    v=q*q+q+1 if fam=='S' else q*q-1; k=q+1 if fam=='S' else q
    l=1; t=p%v
    while t!=1: t=t*p%v; l+=1
    n=(v-1)/l; N=k/l; mu=v/k; c=(p-1)/p
    Y=24.0; W=int(Y*mu)
    # free positions on one side, ordered by distance; orbit representative = min over the orbit
    xs=np.array([x for x in range(1,W+1) if x%p!=0],dtype=np.int64)
    rep=xs.copy(); w=xs.copy()
    for j in range(l-1):
        w=(w*p)%v; rep=np.minimum(rep,w)
    # two-sided windows matter for G0; build for a symmetric pair of sides too (left side: -x)
    xl=(v-xs)%v; repl=xl.copy(); w=xl.copy()
    for j in range(l-1):
        w=(w*p)%v; repl=np.minimum(repl,w)
    def Fd_two(s1,s2):
        a=rep[xs<=s2*mu]; b=repl[xs<=s1*mu]; return len(np.unique(np.concatenate([a,b]))), len(a)+len(b)
    def g(s1,s2):
        Fd,F=Fd_two(s1,s2); return math.exp(lC(n-Fd,N)-lC(n,N))
    # one-sided fit
    ys=np.arange(3,13); lg=np.array([math.log(g(0,y))+c*y for y in ys]); X2=(c*ys)**2
    k1=-float((X2*lg).sum()/(X2*X2).sum())
    # G0 tail via symmetric splits: P(a+b>x) = integral; approximate with g depending on s1+s2 numerically by the
    # average over splits of the two-sided distinct count (cheap: use s1 = s2 = y/2)
    def gs(y): return g(y/2,y/2)
    def tail(kap_or_None,x,useg=True):
        h=0.05
        if useg: f=gs
        else: f=lambda y: math.exp(-c*y-kap_or_None*(c*y)**2)
        return f(x)-x*(f(x+h)-f(x-h))/(2*h)
    xsT=[8,10,12,14,16,18,20]
    target=[tail(None,x) for x in xsT]
    best=min((sum((tail(kp,x,False)-tg)**2/tg for x,tg in zip(xsT,target)),kp) for kp in np.arange(-0.01,0.05,0.0001))
    ret=1-Fd_two(6,6)[0]/Fd_two(6,6)[1]
    print("%-6s p=%d l=%d N=%.1f | 1/(2N)=%.4f  ord/(4k)=%.4f | return fraction at y=12: %.3f | parameter-free kappa: one-sided %.4f, G0-tail %.4f | round-3 fitted %.4f"%(key,p,l,N,1/(2*N),l/(4*k),ret,k1,best[1],R3[key]),flush=True)
