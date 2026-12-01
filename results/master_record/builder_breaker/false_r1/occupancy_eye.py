# SCRIPT: OCCUPANCY_EYE
# From the full window-count histograms (all images, all positions, L = t v/k, t = 1..10) in sweep.jsonl
# (q <= 211), read the vacancy P(N=0), and the 2nd, 3rd, 4th factorial moments of the window count,
# Singer against the same number of random k-subsets, and against the exact hypergeometric values.
import json, math
from math import comb
rows=[json.loads(l) for l in open('sweep.jsonl') if l.startswith('{"q"') and '"occ"' in l]
rows.sort(key=lambda r:r['q'])
def fm(h,j):
    tot=sum(h); return sum(c*math.perm(n,j) for n,c in enumerate(h))/tot
print("q    p  t   P0_S/P0_R  P0_S/P0_hyp  F2_S/hyp  F3_S/hyp  F3_R/hyp  F4_S/hyp  F4_R/hyp")
agg={}
for r in rows:
    q,v,k=r['q'],r['v'],r['k']
    if q<16: continue
    for t in (1,2,3,4,6):
        L=round(t*v/k)
        hS=r['singer']['occ'][t-1]; hR=r['rand']['occ'][t-1]
        P0S=hS[0]/sum(hS); P0R=hR[0]/sum(hR)
        P0h=comb(v-L,k)/comb(v,k)
        def hyp(j): return math.perm(L,j)*math.perm(k,j)/math.perm(v,j)
        row=(P0S/P0R if P0R else float('nan'), P0S/P0h, fm(hS,2)/hyp(2), fm(hS,3)/hyp(3), fm(hR,3)/hyp(3), fm(hS,4)/hyp(4), fm(hR,4)/hyp(4))
        key=('char2' if r['p']==2 else 'other', t)
        agg.setdefault(key,[]).append(row)
        if q in (16,17,32,31,64,67,101,128,127,131,199,211) and t in (2,4,6):
            print("%-4d %-2d %d   %.3f      %.3f        %.4f    %.4f    %.4f    %.4f    %.4f"%((q,r['p'],t)+row))
print("\nmeans over q >= 16:")
for key in sorted(agg):
    a=agg[key]; n=len(a)
    print(key, "n=%d"%n, " ".join("%.4f"%(sum(x[i] for x in a if not math.isnan(x[i]))/n) for i in range(7)))
