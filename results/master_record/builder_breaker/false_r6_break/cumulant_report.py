# SCRIPT: CUMULANT_REPORT
# Reads cumulant.jsonl (CUMULANT_EYE) and the measured far vacancy ratios (round-5 break window_sweep.jsonl and this
# folder's q = 211 row), prints the R3 test, and writes one CSV per set to mixer_eyes/ on the clock t [mean gaps].
# The truncations include the second-cumulant term: ln(P/P_hyp) = (k2-k2h)/2 - (k3-k3h)/6 + (k4-k4h)/24 - ... (far windows do
# NOT inherit the exact all-window second moment, so k2 - k2h is not zero there).
import json, math, glob
rows=[json.loads(l) for l in open('cumulant.jsonl') if l.startswith('{')]
ws=[json.loads(l) for l in open('/home/claude/bb/false_r5_break/window_sweep.jsonl') if l.startswith('{')]+[json.loads(l) for l in open('window_q211.jsonl') if l.startswith('{')]
def meas(fam,q,src,t,which):
    c=[d for d in ws if d['fam']==fam and d['q']==q and d['src']==src]
    if not c: return None
    d=c[-1]; r=next((r for r in d['rows'] if r['t']==t and r['m']==0),None)
    if r is None or r[which]<=0: return None
    return math.log(r[which]/r['hyp_m0'])
for d in rows:
    tag="%s%d_%s"%(d['fam'],d['q'],d['src'])
    f=open('mixer_eyes/cumulant_%s.csv'%tag,'w')
    f.write("t [mean gaps],kappa2-kappa2_hyp far [count^2],E(N)_2/hyp all [ratio],E(N)_3/hyp all [ratio],E(N)_3/hyp far [ratio],kappa3-kappa3_hyp all [count^3],kappa3-kappa3_hyp far [count^3],predicted ln(P/hyp) far, j<=3 [nats],predicted ln(P/hyp) far, j<=4 [nats],measured ln(P_far/hyp) [nats],predicted ln(P/hyp) all, j<=3 [nats],measured ln(P_all/hyp) [nats]\n")
    print("%s (images %d):"%(tag,d['images']))
    for r in d['rows']:
        t=r['t']; mf=meas(d['fam'],d['q'],d['src'],t,'P_far'); ma=meas(d['fam'],d['q'],d['src'],t,'P_all')
        a=r['all']; fa=r['far']
        for w in (a,fa):
            w['pred_ln_ratio_j3']+=w['kappa2_diff']/2; w['pred_ln_ratio_j4']+=w['kappa2_diff']/2
        f.write("%g,%.5f,%.6f,%.6f,%.6f,%.5f,%.5f,%.5f,%.5f,%s,%.5f,%s\n"%(t,fa["kappa2_diff"],a['moment_ratio'][0],a['moment_ratio'][1],fa['moment_ratio'][1],a['kappa'][1]-a['kappa_hyp'][1],fa['kappa'][1]-fa['kappa_hyp'][1],
                fa['pred_ln_ratio_j3'],fa['pred_ln_ratio_j4'],"%.5f"%mf if mf is not None else "",a['pred_ln_ratio_j3'],"%.5f"%ma if ma is not None else ""))
        print("   t=%4.1f  k2-k2h far %+.4f | E3/hyp all %.5f far %.5f | far: predicted ln(P/hyp) j<=3 %+.4f, j<=4 %+.4f, measured %s | all: predicted j<=3 %+.4f, measured %s"%(
            t,fa['kappa2_diff'],a['moment_ratio'][1],fa['moment_ratio'][1],fa['pred_ln_ratio_j3'],fa['pred_ln_ratio_j4'],("%+.4f"%mf) if mf is not None else "n/a",a['pred_ln_ratio_j3'],("%+.4f"%ma) if ma is not None else "n/a"))
    f.close()
