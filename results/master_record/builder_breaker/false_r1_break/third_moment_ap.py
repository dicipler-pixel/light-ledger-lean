# SCRIPT: THIRD_MOMENT_AP
# Is the third-moment shortfall (E3 below hypergeometric) a Singer effect or an any-Sidon-set effect?
# Derived: a Sidon set has no three-term progressions (a + c = 2b breaks the Sidon property), so T(rho) = 0 for
# rho in {2, 1/2, -1}. If T were otherwise flat, E3/main = 1 - [R_L(2)+R_L(1/2)+R_L(-1)] / sum_rho R_L(rho).
# Compare with the builder's measured E3/hypergeometric (kloost3_out.jsonl).
import numpy as np, json
rows={json.loads(l)['q']:json.loads(l) for l in open('/home/claude/bb/false_r1/kloost3_out.jsonl')}
for q in sorted(rows):
    if q<41: continue
    v=q*q+q+1; k=q+1; inv2=pow(2,-1,v)
    out=[]
    for t in (1,2,4):
        L=int(round(t*v/k)); xs=np.arange(-(L-1),L); X,Y=np.meshgrid(xs,xs,indexing='ij')
        w=L-(np.maximum(np.maximum(0,X),Y)-np.minimum(np.minimum(0,X),Y)); w=np.clip(w,0,None)
        ok=(X!=0)&(Y!=0)&(X!=Y)&(w>0); tot=w[ok].sum()
        ap=w[ok&((Y==2*X)|(2*Y==X)|(Y==-X))].sum()
        pred=1-ap/tot; meas=rows[q]['t%d'%t]['ratio']
        out.append("t=%d L=%d: AP-only prediction %.4f, measured %.4f, share of shortfall explained %.0f%%"%(t,L,pred,meas,100*(1-pred)/(1-meas) if meas<1 else float('nan')))
    print("q=%d  "%q+" | ".join(out))
