# SCRIPT: COMPARE_MODEL_REAL
# Like-for-like T2 reading with the large-deviation prefactor put back: for each family and q, the real best bubble
# per m (all images; round-3 full_*.out at 2048/4096, round-1-break fixed-point search at 8192) against the
# compound-Poisson model simulated at the SAME image count M and the same bubble rule (cp_model_sim, 3 seeds).
# Readings: best excess (real, model mean and range), the m where it is reached, and the shape ratio
# t_real(m)/t_model(m) over m = 4..60, whose inverse is the ratio of inferred rates ln M/t with the prefactor included.
import json, math, re, numpy as np
def real_profile(fam,q):
    if q in (2048,4096):
        txt=open('/home/claude/bb/false_r3/full_%s%d.out'%(fam,q)).read()
        hdr=re.search(r'k (\d+) v (\d+)',txt); k=int(hdr.group(1)); v=int(hdr.group(2))
        prof={int(a):int(b) for a,b in re.findall(r'^m (\d+) L (\d+)',txt,re.M)}
    else:
        d=json.load(open('/home/claude/bb/false_r1_break/fp_%s%d.json'%(fam,q))); k=d['k']; v=d['v']
        prof={r[0]:r[3] for r in d['best']}
    return k,v,prof
rows=[]
for fam,q in (('S',2048),('B',2048),('S',4096),('B',4096),('S',8192),('B',8192)):
    k,v,prof=real_profile(fam,q); mu=v/k
    E_real={m:k-m-math.sqrt(v-L) for m,L in prof.items()}
    sims=[]
    for seed in (1,2,3):
        try: sims.append({int(a):(float(b),float(c)) for a,b,c in (l.split() for l in open('cpm_%s%d_s%d.txt'%(fam,q,seed)))})
        except FileNotFoundError: pass
    if not sims: continue
    Es=[max(s[m][1] for m in s) for s in sims]; ms=[max(s,key=lambda m:s[m][1]) for s in sims]
    mr=max(E_real,key=E_real.get)
    ratios=[]
    for m in range(4,61):
        if m in prof:
            tr=prof[m]/mu; tm=np.mean([s[m][0] for s in sims]); ratios.append(tr/tm)
    print("%s %d | real best %.2f at m=%d | model best %.2f (range %.2f-%.2f) at m=%s | t_real/t_model over m=4..60: mean %.3f (min %.3f max %.3f)"%(
        fam,q,E_real[mr],mr,np.mean(Es),min(Es),max(Es),ms,np.mean(ratios),min(ratios),max(ratios)),flush=True)
