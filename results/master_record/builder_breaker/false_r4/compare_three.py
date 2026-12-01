# SCRIPT: COMPARE_THREE
# Item 3: like-for-like second measurement. For each family and q: the real best bubble per m (all images; round-3
# full_*.out at 2048/4096, round-1-break fixed-point search fp_*8192.json at 8192), the compound-Poisson model without
# thinning (round-3-break cpm files) and the orbit model with the corrected thinning (orbit_model_sim, om files), all at
# the real image count M and with the same bubble rule. Readings: best excess (mean and range over 3 seeds) and the
# shape ratios t_real/t_model over m = 4..60 (a power law in the excess needs t_real/t_model to grow without bound).
import json, math, re, numpy as np
def real_profile(fam,q):
    if q in (2048,4096):
        txt=open('/home/claude/bb/false_r3/full_%s%d.out'%(fam,q)).read()
        hdr=re.search(r'k (\d+) v (\d+)',txt); k=int(hdr.group(1)); v=int(hdr.group(2))
        prof={int(a):int(b) for a,b in re.findall(r'^m (\d+) L (\d+)',txt,re.M)}
    else:
        d=json.load(open('/home/claude/bb/false_r1_break/fp_%s%d.json'%(fam,q))); k=d['k']; v=d['v']; prof={r[0]:r[3] for r in d['best']}
    return k,v,prof
def load(pat):
    out=[]
    for s in (1,2,3):
        try: out.append({int(a):(float(b),float(c)) for a,b,c in (l.split() for l in open(pat%s))})
        except FileNotFoundError: pass
    return out
for fam,q in (('S',2048),('B',2048),('S',4096),('B',4096),('S',8192),('B',8192)):
    k,v,prof=real_profile(fam,q); mu=v/k
    Er={m:k-m-math.sqrt(v-L) for m,L in prof.items()}; mr=max(Er,key=Er.get)
    row="%s %d | real %.2f (m=%d)"%(fam,q,Er[mr],mr)
    for lab,pat in (('compound-Poisson','/home/claude/bb/false_r3_break/cpm_%s%d_s%%d.txt'%(fam,q)),('orbit model','om_%s%d_s%%d.txt'%(fam,q))):
        sims=load(pat)
        if not sims: row+=" | %s: missing"%lab; continue
        Es=[max(s[m][1] for m in s) for s in sims]
        rat=[ (prof[m]/mu)/np.mean([s[m][0] for s in sims]) for m in range(4,61) if m in prof]
        row+=" | %s best %.2f (%.2f-%.2f), t_real/t_model %.3f"%(lab,np.mean(Es),min(Es),max(Es),np.mean(rat))
    print(row,flush=True)
