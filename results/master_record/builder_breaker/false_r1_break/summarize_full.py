# SCRIPT: SUMMARIZE_FULL
# One-number summaries from full.jsonl: largest-gap ratio minus the generic extreme-value prediction, by family and characteristic;
# best excess E* set minus random and minus random-invariant; deficit ratio at v/2.
import json, math, numpy as np
rows=[json.loads(l) for l in open('full.jsonl') if 'err' not in l]
g=0.5772156649
def Es(d,st): return max(d['k']-m-math.sqrt(d['v']-L) for m,L in enumerate(st['Lmax']) if L>0)
grp={}
for d in rows:
    if d['q']<100: continue
    mu=d['v']/d['k']; M=d['nimg']; k=d['k']
    gen=(math.log(k*M)+g)/math.log(k)
    key=(d['fam'], 'p=2' if d['p']==2 else ('prime q' if d['p']==d['q'] else 'other prime powers'))
    grp.setdefault(key,[]).append((d['set']['Gmax']/(mu*math.log(k))-gen, d['rand']['Gmax']/(mu*math.log(k))-gen, Es(d,d['set'])-Es(d,d['rand']), (Es(d,d['set'])-Es(d,d['rinv'])) if 'rinv' in d else np.nan, d['set']['defmax'][2]/d['rand']['defmax'][2]))
for key,v in sorted(grp.items()):
    a=np.array(v); print("%s %-20s n=%2d  Gratio-gen: set %+.2f rand %+.2f | E* set-rand %+.2f  set-rinv %+.2f | deficit ratio %.2f"%(key[0],key[1],len(a),a[:,0].mean(),a[:,1].mean(),a[:,2].mean(),np.nanmean(a[:,3]),a[:,4].mean()))
