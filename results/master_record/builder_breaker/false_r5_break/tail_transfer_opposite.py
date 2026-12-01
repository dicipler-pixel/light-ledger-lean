# SCRIPT: TAIL_TRANSFER_OPPOSITE
# (f) The failed Sidon tail transfer, tried the opposite way. The builder fitted the Sidon term ON the fixed-point gap
# at one q and transferred it to other q (failed: chi-square 184-663 against 37.8 with no term). Opposite: take the Sidon
# term from GENERIC windows (away from every doubling resonance; WINDOW_EYE, real / dilate null, empty windows), where it
# reads  ln[P_real / P_rinv] = -c t^3 / q  (c measured on Singer 2048 generic windows only), and carry it to the fixed
# point through the half-cost map: an empty fixed-point gap of x mean gaps needs only its odd sites empty, i.e. the
# generic cost of x/2 mean gaps. Zero parameters are fitted on fixed-point data. Prediction for #(G0 > x):
#     orbit-law count * exp(-c (x/2)^3 / q).
# Variants: c per family (Bose c from Bose 2048 generic windows); no halving (x instead of x/2) as the control.
# Data: the builder's real counts and orbit-law counts (false_r5/g0_tails.out), x = 8, 12, 16, 20, all six sets.
import json, math, numpy as np
XS=np.array([8,12,16,20])
data={('S',2048):([4910,840,110,17],[4797.3,853.4,134.8,19.9]),('B',2048):([5281,921,139,17],[5277.1,941.0,149.3,22.2]),
 ('S',4096):([12572,2199,357,42],[12549.1,2295.2,378.3,58.4]),('B',4096):([12629,2341,351,48],[12391.2,2269.7,375.1,58.2]),
 ('S',8192):([65877,12203,2017,315],[65996.1,12264.4,2070.5,328.6]),('B',8192):([78215,14536,2309,352],[77906.2,14486.9,2448.8,389.4])}
rows=[json.loads(l) for l in open('window_sweep.jsonl') if l.startswith('{')]
def gen_c(fam,q):
    real=[d for d in rows if d['fam']==fam and d['q']==q and d['src']=='real'][0]
    nulls=[d for d in rows if d['fam']==fam and d['q']==q and d['src']!='real']
    cs=[]
    for t in (8.0,10.0,12.0):
        pr=next(r['P_far'] for r in real['rows'] if r['t']==t and r['m']==0)
        pn=np.mean([next(r['P_far'] for r in d['rows'] if r['t']==t and r['m']==0) for d in nulls])
        cs.append(-math.log(pr/pn)*q/t**3)
    return float(np.mean(cs)),cs,len(nulls)
cS,csS,nS=gen_c('S',2048); cB,csB,nB=gen_c('B',2048)
print("generic-window Sidon constant c (ln real/null = -c t^3/q, t = 8, 10, 12): Singer 2048 %.3f %s (%d null seeds); Bose 2048 %.3f %s (%d)"%(cS,np.round(csS,3).tolist(),nS,cB,np.round(csB,3).tolist(),nB))
def chi(cfun,half=True,label=''):
    tot=0; zs=[]
    for (fam,q),(o,nl) in data.items():
        o=np.array(o,float); nl=np.array(nl,float); y=XS/2 if half else XS
        pred=nl*np.exp(-cfun(fam)*y**3/q); z=(o-pred)/np.sqrt(pred); tot+=float((z**2).sum()); zs.append("%s%d %s"%(fam,q,np.round(z,1).tolist()))
    print("%-58s chi-square over 24 points = %6.1f | %s"%(label,tot," ; ".join(zs)))
chi(lambda f:0.0,label='no Sidon term (orbit law)')
chi(lambda f:cS,label='c from Singer 2048 generic windows, half-cost map')
chi(lambda f:cS if f=='S' else cB,label='c per family (generic windows), half-cost map')
chi(lambda f:cS,half=False,label='control: c from Singer generic, NO halving')
# builder's direction reversed: fit on the largest q (8192) fixed-point data, transfer DOWN with c t^3/q scaling
best=None
for c in np.arange(0,3,0.005):
    o,nl=map(np.array,data[('S',8192)]); pred=nl*np.exp(-c*(XS/2)**3/8192); e=float((((o-pred)/np.sqrt(pred))**2).sum())
    if best is None or e<best[0]: best=(e,c)
print("fit on Singer 8192 fixed-point data alone (half-cost map): c = %.3f"%best[1])
chi(lambda f:best[1],label='c fitted at Singer 8192, transferred to all q')
