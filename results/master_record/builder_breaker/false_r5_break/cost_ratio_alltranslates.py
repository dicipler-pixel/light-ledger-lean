# SCRIPT: COST_RATIO_ALLTRANSLATES
# (e) The builder's centre/off-centre cost ratio recomputed with the off-centre side taken from ALL translates away
# from the doubling resonances (WINDOW_EYE P_far, about 10^11 windows), instead of 8 fixed centres (three of which sit
# within 3.5 mean gaps of each other: 480.5, 482.6, 484.0). Centre values are the builder's (control_*.out).
# Also the expected NUMBER of off-centre empty windows behind the builder's l = 10, 12 entries.
import json, math
rows=[json.loads(l) for l in open('window_sweep.jsonl')]
centre={('S','real'):{8:1.73e-2,10:6.22e-3,12:1.93e-3},('S','1'):{8:1.57e-2,10:5.50e-3,12:1.96e-3},('S','2'):{8:1.77e-2,10:6.02e-3,12:2.31e-3}}
builder_off={('S','real'):{8:2.82e-4,10:4.13e-5,12:6.88e-6}}
for (fam,src),cd in centre.items():
    d=[x for x in rows if x['fam']==fam and x['q']==2048 and x['src']==src][0]
    for l,c in cd.items():
        pf=next(r['P_far'] for r in d['rows'] if r['t']==float(l) and r['m']==0)
        s="%s 2048 %-4s l=%d: centre %.3e, off (all far translates) %.3e, cost ratio %.3f"%(fam,src,l,c,pf,math.log(c)/math.log(pf))
        if (fam,src) in builder_off:
            bo=builder_off[(fam,src)][l]; s+=" | builder's 8 centres: off %.2e -> ratio %.3f, resting on %.1f empty windows"%(bo,math.log(c)/math.log(bo),bo*8*54498)
        print(s)
