# SCRIPT: ANALYZE_FULL
# Reads full.jsonl (break_eye full mode) and prints the breaker's tables:
#  A. fixed-point gap vs the prediction 2p/(p-1) mean gaps (or flanking gaps p/(p-1) when 0 is a mark), set / random-invariant / random
#  B. largest gap ratio Gamma/((v/k) ln k) vs the generic extreme-value prediction (ln(kM)+gamma)/ln k and the fixed-point one
#  C. enrichment of the largest gap at the fixed point; best excess E* = max_m (k - m - sqrt(v - L_m)), set / random / random-invariant
#  D. walls: outer gaps at the fixed-point walls, orbit marks 2b,4b,8b,16b (inner, outer), and gap-conditioned outer walls for generic gaps
#  E. long-window deficits, set / random
import json, math, sys
rows=[json.loads(l) for l in open(sys.argv[1] if len(sys.argv)>1 else 'full.jsonl') if 'err' not in l]
g=0.5772156649
def Estar(d,st):
    v=d['v'];k=d['k']; return max(k-m-math.sqrt(v-L) for m,L in enumerate(st['Lmax']) if L>0)
def Earg(d,st):
    v=d['v'];k=d['k']; vals=[(k-m-math.sqrt(v-L),m) for m,L in enumerate(st['Lmax']) if L>0]; e,m=max(vals); return m, st['c0'][m]
print("A/B/C  fam q p M 0inD' | G0 set rinv rand pred | 2*sizebiased | Gratio set rand | genpred fppred | hits/exp | E* set rand rinv (m*,at0)")
for d in rows:
    S,R=d['set'],d['rand']; RI=d.get('rinv',{}); p=d['p']; v,k,M=d['v'],d['k'],d['nimg']; mu=v/k
    if d['zero_in']: g0="flank %.2f/%.2f (pred %.2f)"%(S['flankL'],S['flankR'],p/(p-1)); 
    else: g0="%.2f %s %.2f pred %.2f"%(S['G0_mean'],("%.2f"%RI['G0_mean']) if 'G0_mean' in RI else '-',R['G0_mean'],2*p/(p-1))
    gr=lambda st:(st['Gmax'])/(mu*math.log(k))
    gen=(math.log(k*M)+g)/math.log(k); fp=(p/(p-1))*(math.log(M)+math.log(math.log(M))+g)/math.log(k)
    ms,c0=Earg(d,S)
    print("%s %5d %4d %7d %d | %s | %.2f | %.2f %.2f | %.2f %.2f | %d/%.1f | %.2f %.2f %s (m=%d,at0=%d)"%(d['fam'],d['q'],p,M,d['zero_in'],g0,2*S['mean_sizebiased'],gr(S),gr(R),gen,fp,S['hitsMax'],S['expHits'],Estar(d,S),Estar(d,R),("%.2f"%Estar(d,RI)) if RI else '-',ms,c0))
print("\nD  walls (in mean gaps): fixed-point outer L/R; orbit 2^j b inner and outer, j=1..4 [model 2,4/3,8/7,16/15 inner; 4/3,8/7,16/15,32/31 outer]; set | rinv")
for d in rows:
    S=d['set']; RI=d.get('rinv',{})
    if 'outerL' in S and d['p']<=7:
        print("%s %5d p=%d set outer %.2f/%.2f inner %s outer %s | rinv outer %s inner %s outer %s"%(d['fam'],d['q'],d['p'],S['outerL'],S['outerR'],S['orb_inner'],S['orb_outer'],
              ("%.2f/%.2f"%(RI['outerL'],RI['outerR'])) if 'outerL' in RI else '-',RI.get('orb_inner'),RI.get('orb_outer')))
print("\nD2 generic gaps: mean outer wall (avg of the two neighbours, mean gaps) for gaps in bins G/mu = [4,5),[6,7),[8,10) : set | rand | rinv")
for d in rows:
    def ob(st):
        if not st: return '-'
        out=[]
        for lo,hi in ((4,5),(6,7),(8,10)):
            n=sum(st['outer_by_bin'][b][0] for b in range(lo,hi)); s=sum(st['outer_by_bin'][b][0]*st['outer_by_bin'][b][1] for b in range(lo,hi))
            out.append("%.3f(%d)"%(s/n if n else float('nan'),n))
        return ' '.join(out)
    print("%s %5d | %s | %s | %s"%(d['fam'],d['q'],ob(d['set']),ob(d['rand']),ob(d.get('rinv'))))
print("\nE  largest deficits at L = 64mu, 256mu, v/2 : set / rand (ratio at v/2)")
for d in rows:
    a,b=d['set']['defmax'],d['rand']['defmax']
    print("%s %5d  %s  /  %s   ratio %.2f"%(d['fam'],d['q'],a,b,a[2]/b[2] if b[2] else float('nan')))
