# SCRIPT: COMPARE_RINV
# Like-for-like second measurement with the dilate-of-one-set null: t_real/t_rinv averaged over m = 4..60 at matched m
# (exactly the round-4 COMPARE_THREE statistic), with rinv = all dilates of ONE random orbit union (RINV_DILATE_BUBBLES
# profiles), beside the round-4 fresh-orbit model (om files). Per seed, so the seed spread is visible.
import math, re, numpy as np, glob
def real_profile(fam,q):
    txt=open('/home/claude/bb/false_r3/full_%s%d.out'%(fam,q)).read()
    hdr=re.search(r'k (\d+) v (\d+)',txt); k=int(hdr.group(1)); v=int(hdr.group(2))
    return k,v,{int(a):int(b) for a,b in re.findall(r'^m (\d+) L (\d+)',txt,re.M)}
for fam,q in (('S',2048),('B',2048)):
    k,v,prof=real_profile(fam,q); mu=v/k
    out=[]
    for lab,pat in (('rinv dilates','rinvprof_%s%d_s*.txt'%(fam,q)),('fresh-orbit model (round 4)','/home/claude/bb/false_r4/om_%s%d_s*.txt'%(fam,q))):
        per=[]; bests=[]
        for f in sorted(glob.glob(pat)):
            sim={int(a):(float(b),float(c)) for a,b,c in (l.split() for l in open(f))}
            per.append(np.mean([(prof[m]/mu)/sim[m][0] for m in range(4,61) if m in prof and m in sim]))
            bests.append(max(e for _,e in sim.values()))
        print("%s %d %-28s: t_real/t_model per seed %s ; mean %.3f ; best excess per seed %s"%(fam,q,lab,["%.3f"%z for z in per],np.mean(per),["%.2f"%z for z in bests]))
