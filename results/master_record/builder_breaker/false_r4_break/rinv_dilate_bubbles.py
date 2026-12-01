# SCRIPT: RINV_DILATE_BUBBLES
# (also writes the full per-m profile to rinvprof_<fam><q>_s<seed>.txt as lines 'm t excess', the format of the
#  round-4 om_*.txt files, so COMPARE_RINV can compute t_real/t_model exactly as COMPARE_THREE does)
# The decisive test of the round-4 "Sidon cost" reading (section 4 of the build). The orbit model draws a FRESH
# random orbit union for every image; the real records are the best over all dilates of ONE fixed set.
# Here: ONE random union of full doubling orbits (rinv) with exactly k marks (full orbits plus short orbits to
# fix the residue when possible), then the round-3 full-breadth search bubble_any over ALL its distinct dilates
# (bubbles holding up to 110 marks) - the real search, with only the Sidon property removed.
# If rinv-dilates match the real records, the 5-16% "Sidon cost" is a fresh-versus-dilate artefact;
# if they match the orbit model, the cost is real.
import numpy as np, subprocess, sys, math
BA='/home/claude/bb/false_r3/bubble_any'
def orbits(v,p):
    seen=np.zeros(v,bool); out=[]
    for x in range(1,v):
        if seen[x]: continue
        o=[]; y=x
        while not seen[y]: seen[y]=True; o.append(y); y=y*p%v
        out.append(o)
    return out
for spec in sys.argv[1:]:
    fam,q,seed=spec.split(':'); q=int(q); seed=int(seed); p=2
    v=q*q+q+1 if fam=='S' else q*q-1; k=q+1 if fam=='S' else q
    rng=np.random.default_rng(seed)
    O=orbits(v,p); L=max(len(o) for o in O)
    full=[o for o in O if len(o)==L]; short=[o for o in O if len(o)<L]
    nfull=k//L; rem=k-nfull*L
    # choose a subset of short orbits summing to rem (small search), else take nfull full orbits and report size
    pick_short=[]
    sizes=[len(o) for o in short]
    import itertools
    found=None
    for r in range(0,4):
        for comb in itertools.combinations(range(len(short)),r):
            if sum(sizes[i] for i in comb)==rem: found=comb; break
        if found is not None: break
    if found is None: found=()
    S=[x for i in rng.choice(len(full),nfull,replace=False) for x in full[i]]+[x for i in found for x in short[i]]
    inp="%d %d 110\n"%(v,p)+" ".join(map(str,S))+"\n"
    out=subprocess.run([BA],input=inp,capture_output=True,text=True).stdout
    best=[l for l in out.splitlines() if l.startswith('BEST')][0]
    import re
    with open('rinvprof_%s%d_s%d.txt'%(fam,q,seed),'w') as f:
        for mm,LL,e in re.findall(r'^m (\d+) L (\d+) excess ([-\d.]+)',out,re.M):
            f.write('%s %.4f %s\n'%(mm,int(LL)*len(S)/v,e))
    print("%s q=%d seed %d: rinv size %d (k=%d; %d full orbits of %d, short orbits %s) | %s"%(fam,q,seed,len(S),k,nfull,L,[sizes[i] for i in found],best),flush=True)
