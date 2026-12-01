# SCRIPT: ANALYZE_BUBBLE_SWEEP
# Reads sweep.jsonl (+ q4096_bubble.json) and prints the eye readings:
#  - largest gap ratio Gamma/((v/k) ln k), Singer vs the same number of random k-subsets,
#    and the random-model (Gumbel) prediction (v/k)(ln(k*M)+0.5772)/ln k for M distinct images;
#  - best excess from cutting a bubble holding m marks: E_m = k - m - sqrt(v - L_m), best over m;
#  - mean (over images) of the longest m-bubble, Singer minus random, in standard errors;
#  - squares (Baer structure) versus non-squares.
import json, math, sys
rows=[json.loads(l) for l in open('sweep.jsonl') if l.strip().startswith('{"q"')]
try: rows.append(json.loads(open('q4096_bubble.json').read()))
except Exception: pass
rows.sort(key=lambda r:r['q'])
def issq(q):
    r=int(round(math.isqrt(q))); return r*r==q
out=[]
print("q      v         M      Gamma  ratioS ratioR  pred   Ebest_S(m)   Ebest_R(m)  E0_S   z_mean(m=0) z_mean(m=4)")
for r in rows:
    q,v,k,M=r['q'],r['v'],r['k'],r['nimg']
    S,R=r['singer'],r['rand']
    base=(v/k)*math.log(k)
    G=S['Lmax'][0]+1; GR=R['Lmax'][0]+1
    pred=(v/k)*(math.log(k*M)+0.5772)/base
    def best(T):
        b=(-9,None)
        for m,L in enumerate(T['Lmax']):
            if L<=0: continue
            e=k-m-math.sqrt(v-L)
            if e>b[0]: b=(e,m)
        return b
    eS,mS=best(S); eR,mR=best(R)
    e0=k-math.sqrt(v-S['Lmax'][0])
    def z(m):
        if m>=len(S['Lmean']) or S['Lsd'][m]==0: return float('nan')
        se=math.sqrt((S['Lsd'][m]**2+R['Lsd'][m]**2)/M)
        return (S['Lmean'][m]-R['Lmean'][m])/se if se>0 else float('nan')
    out.append(dict(q=q,v=v,k=k,M=M,G=G,ratioS=G/base,ratioR=GR/base,pred=pred,eS=eS,mS=mS,eR=eR,mR=mR,e0=e0,z0=z(0),z4=z(4),sq=issq(q),
                    lnN=math.log(v)))
    if q in (16,17,25,27,31,49,64,81,101,121,128,169,199,211,256,289,331,343,361,397,409,512,521,625,641,729,733,841,853,961,967,1024,1031,1327,1331,1369,1373,1681,1693,2048,2053,2179,2187,4096) :
        print("%-6d %-9d %-6d %-6d %.3f  %.3f  %.3f  %6.3f(%2d)  %6.3f(%2d)  %6.3f  %+6.2f  %+6.2f"%(q,v,M,G,G/base,GR/base,pred,eS,mS,eR,mR,e0,z(0),z(4)))
json.dump(out,open('bubble_summary.json','w'),indent=0)
# fits of best excess against ln q
import statistics as st
def fit(xs,ys):
    mx,my=st.mean(xs),st.mean(ys); b=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs); return b,my-b*mx
for lo in (16,64,200):
    sel=[o for o in out if o['q']>=lo]
    b,a=fit([math.log(o['q']) for o in sel],[o['eS'] for o in sel]); bR,aR=fit([math.log(o['q']) for o in sel],[o['eR'] for o in sel])
    b0,a0=fit([math.log(o['q']) for o in sel],[o['e0'] for o in sel])
    print("q>=%d (n=%d): best excess Singer = %.3f ln q %+.3f ; random = %.3f ln q %+.3f ; gap-only Singer = %.3f ln q %+.3f"%(lo,len(sel),b,a,bR,aR,b0,a0))
# fraction of q where Singer best excess beats random
sel=[o for o in out if o['q']>=16]
print("Singer best excess > random best excess in %d of %d q"%(sum(o['eS']>o['eR'] for o in sel),len(sel)))
print("m achieving best excess (Singer): ",sorted(set((o['mS']) for o in sel)), " mean m=%.2f"%st.mean(o['mS'] for o in sel))
for lab,cond in (("squares",lambda o:o['sq']),("non-squares",lambda o:not o['sq'])):
    s=[o for o in sel if cond(o)]
    print("%s n=%d: mean(ratioS-pred)=%+.3f  mean(ratioS-ratioR)=%+.3f  mean z(m=0)=%+.2f  mean z(m=4)=%+.2f"%(lab,len(s),st.mean(o['ratioS']-o['pred'] for o in s),st.mean(o['ratioS']-o['ratioR'] for o in s),st.mean(o['z0'] for o in s),st.mean(o['z4'] for o in s if not math.isnan(o['z4']))))
