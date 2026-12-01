# SCRIPT: T2_SHARP
# Item 4: what growth law, and what would tell (ln N)^c from N^eps.
# (a) Record qualities b(R) = k - sqrt(length) along q = 2^m (Rokicki-Dogon table m = 11..21, fetched 1 Dec 2026; the lane's
#     certified values at m = 11, 12, 13 are the same rulers). Per-doubling increments, their trend (slope per doubling with
#     standard error) against each law's predicted trend: a log law gives constant increments, (ln N)^c increments growing like
#     (ln N)^(c-1), N^eps increments growing geometrically by 2^(2 eps) per doubling.
# (b) Where the three fitted laws separate by more than 3 residual standard deviations (extrapolation, conjecture).
# (c) Mechanism eye: excess from a long arc needs a window of length t mean gaps holding at most t/2 - (excess) marks.
#     Measure the half-density large-deviation rate I(t) = -ln P(count in a window of t mean gaps <= t/2) / t over all
#     mark-anchored windows of sampled images (Singer prime q), against uniform random sets and Poisson (I -> 0.1534).
#     A power-law excess (T2) needs I(t) -> 0 along some family; a positive limit gives logarithmic excess.
import numpy as np, math, subprocess, json
RD={11:16.70,12:19.87,13:22.13,14:24.60,15:28.74,16:31.23,17:36.65,18:33.97,19:35.90,20:38.39,21:40.76}
m=np.array(sorted(RD)); b=np.array([RD[i] for i in m]); inc=np.diff(b); mm=m[1:]
X=np.column_stack([mm-mm.mean(),np.ones_like(mm,dtype=float)]); c,res,_,_=np.linalg.lstsq(X,inc,rcond=None)
r=inc-X@c; s2=(r**2).sum()/(len(inc)-2); se=math.sqrt(s2/((mm-mm.mean())**2).sum())
print("(a) increments per doubling:",np.round(inc,2)," mean %.2f sd %.2f; trend %.3f +- %.3f per doubling"%(inc.mean(),inc.std(ddof=1),c[0],se))
lnN=lambda mm_:2*mm_*math.log(2)
laws={'log':lambda x:1.720*x-8.25,'polylog':lambda x:0.440*x**1.358,'power':lambda x:7.302*math.exp(0.0619*x)}
for name,f in laws.items():
    incs=[f(lnN(j+1))-f(lnN(j)) for j in range(11,21)]
    print("    %-8s predicted increments m=11->12: %.2f, m=20->21: %.2f, trend %.3f per doubling"%(name,incs[0],incs[-1],(incs[-1]-incs[0])/9))
sd=1.6
print("(b) residual sd about %.1f; first m where laws differ by > 3 sd (= %.1f):"%(sd,3*sd))
for a_,b_ in (('log','polylog'),('log','power'),('polylog','power')):
    mstar=next((j for j in range(21,200) if abs(laws[a_](lnN(j))-laws[b_](lnN(j)))>3*sd),None)
    print("    %s vs %s: m = %s  (q = 2^%s, N about 10^%.0f)"%(a_,b_,mstar,mstar,2*mstar*math.log10(2) if mstar else 0))
# (c) half-density rate
rng=np.random.default_rng(1)
print("(c) half-density rate I(t) = -ln P(count <= t/2)/t, mark-anchored windows")
for q in (509,1021,2039):
    v=q*q+q+1; k=q+1; mu=v/k
    D=np.array(subprocess.run(['./break_eye','S',str(q),str(q),'1','dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    us=[int(u) for u in rng.integers(1,v,2000) if math.gcd(int(u),v)==1][:1500]
    out={}
    for lab in ('singer','random'):
        tot={t:0 for t in (8,16,24,32,40)}; hit={t:0 for t in tot}
        for u in us:
            x=np.sort((u*D)%v) if lab=='singer' else np.sort(rng.choice(v,k,replace=False))
            xx=np.concatenate([x,x+v])
            for t in tot:
                L=t*mu; j=np.searchsorted(xx,x+L,side='right'); cnt=j-np.arange(k)-1
                tot[t]+=k; hit[t]+=int((cnt<=t/2).sum())
        out[lab]={t:(-math.log(hit[t]/tot[t])/t if hit[t] else float('inf')) for t in tot}
    pois={t:-math.log(sum(math.exp(-t)*t**j/math.factorial(j) for j in range(int(t/2)+1)))/t for t in (8,16,24,32,40)}
    print("   q=%d  "%q+" | ".join("t=%d: S %.3f R %.3f Pois %.3f"%(t,out['singer'][t],out['random'][t],pois[t]) for t in (8,16,24,32,40)),flush=True)
