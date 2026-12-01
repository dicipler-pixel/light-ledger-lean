# SCRIPT: TRANSFER_RULES_EYE
# Target (2): before accepting the half-cost transfer (Sidon term of generic windows carried to the fixed-point gap at
# half length, c = 0.396 from Singer 2048), try other transfer rules on the SAME budget: no parameter is fitted on
# fixed-point data; every constant comes from generic-window data (round-5 break WINDOW_EYE, real / dilate null).
# Rules for the predicted count #(G0 > x) = orbit-law count * exp(-Y(x)):
#   R_a (a = 0, 1, 2, 3): Y = c3 (x/2)^a x^(3-a) / q     -- a = 3 is the half-cost rule, a = 0 is no halving; a = 1, 2 halve
#                                                         only the count part (the Sidon term read as count^a x length^(3-a))
#   R_pow: Y = A (x/2)^s / q with (A, s) the free power law fitted to the Sidon part of Singer 2048 generic windows, t = 6..14
#   R_quad: Y = c2 (x/2)^2 / q with c2 from the same generic data (quadratic shape)
# Data: real fixed-point tail counts and orbit-law counts (round-5 build g0_tails.out), x = 8, 12, 16, 20, six sets.
# Each set's per-x predictions go to mixer_eyes/ on the clock x [mean gaps].
import json, math, numpy as np
XS=np.array([8.,12.,16.,20.])
data={('S',2048):([4910,840,110,17],[4797.3,853.4,134.8,19.9]),('B',2048):([5281,921,139,17],[5277.1,941.0,149.3,22.2]),
 ('S',4096):([12572,2199,357,42],[12549.1,2295.2,378.3,58.4]),('B',4096):([12629,2341,351,48],[12391.2,2269.7,375.1,58.2]),
 ('S',8192):([65877,12203,2017,315],[65996.1,12264.4,2070.5,328.6]),('B',8192):([78215,14536,2309,352],[77906.2,14486.9,2448.8,389.4])}
rows=[json.loads(l) for l in open('/home/claude/bb/false_r5_break/window_sweep.jsonl') if l.startswith('{')]
def P(fam,q,src,t):
    d=[d for d in rows if d['fam']==fam and d['q']==q and d['src']==src][-1]
    return next(r['P_far'] for r in d['rows'] if r['t']==t and r['m']==0)
ts=[6.,8.,10.,12.,14.]; yS=[-math.log(P('S',2048,'real',t)/np.mean([P('S',2048,s,t) for s in ('1','2')])) for t in ts]
q0=2048
c3=float(np.mean([y*q0/t**3 for y,t in zip(yS,ts) if t in (8.,10.,12.)]))
c2=float(np.mean([y*q0/t**2 for y,t in zip(yS,ts) if t in (8.,10.,12.)]))
s,lnA=np.polyfit(np.log(ts),np.log(np.array(yS)*q0),1); A=math.exp(lnA)
print("generic-window Sidon part, Singer 2048 (t = 6..14): y_S = %s ; c3 (t=8..12) = %.3f ; c2 (t=8..12) = %.2f ; free power law y_S = %.3f t^%.2f / q"%(np.round(yS,3).tolist(),c3,c2,A,s))
rules={'R_3 half-cost (count^3)':lambda x,q:c3*(x/2)**3/q,'R_2 (count^2 x length)':lambda x,q:c3*(x/2)**2*x/q,
       'R_1 (count x length^2)':lambda x,q:c3*(x/2)*x**2/q,'R_0 no halving':lambda x,q:c3*x**3/q,
       'R_pow free power at x/2':lambda x,q:A*(x/2)**s/q,'R_quad quadratic at x/2':lambda x,q:c2*(x/2)**2/q,'none (orbit law)':lambda x,q:0.0}
res={}
for name,Y in rules.items():
    chi=0; per=[]
    for (fam,q),(o,nl) in data.items():
        o=np.array(o,float); nl=np.array(nl,float); pred=nl*np.exp(-np.array([Y(x,q) for x in XS])); z=(o-pred)/np.sqrt(pred); chi+=float((z**2).sum()); per.append(float((z**2).sum()))
    res[name]=(chi,per); print("  %-26s chi-square (24 points) %7.1f | per set S2048 B2048 S4096 B4096 S8192 B8192: %s"%(name,chi,np.round(per,1).tolist()))
for (fam,q),(o,nl) in data.items():
    with open('mixer_eyes/transfer_%s%d.csv'%(fam,q),'w') as f:
        f.write("x [mean gaps],observed count [images],orbit-law count [images]"+"".join(",predicted %s [images]"%n.split(' ')[0] for n in rules if n!='none (orbit law)')+"\n")
        for i,x in enumerate(XS):
            f.write("%g,%d,%.1f"%(x,o[i],nl[i])+"".join(",%.1f"%(nl[i]*math.exp(-Y(x,q))) for n,Y in rules.items() if n!='none (orbit law)')+"\n")
