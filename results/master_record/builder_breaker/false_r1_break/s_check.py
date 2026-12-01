# SCRIPT: S_CHECK
# Independent recomputation of the third-rung sum S(h) = sum_rho T(rho) e(h rho / v) from the breaker's own Singer
# construction (different hyperplane and field code from the builder). T(rho) is invariant under translation and
# dilation, so max|S| must match the builder's numbers exactly if both constructions are right. Also the derived
# bound B <= 8 against the measured B (builder's kloost3_out.jsonl).
import numpy as np, subprocess, json, math
B={json.loads(l)['q']:json.loads(l) for l in open('/home/claude/bb/false_r1/kloost3_out.jsonl')}
for q in (41,89):
    v=q*q+q+1;k=q+1
    D=np.array(subprocess.run(['./break_eye2','S',str(q),str(q),'1','dump','2'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    inv=np.array([0]+[pow(i,v-2,v) for i in range(1,v)],dtype=np.int64); T=np.zeros(v,np.int64)
    for d1 in D:
        e=(D-d1)%v; e=e[e!=0]; rho=(e[None,:]*inv[e][:,None])%v; mask=~np.eye(len(e),dtype=bool); np.add.at(T,rho[mask],1)
    S=np.abs(np.fft.fft(T))[1:]
    zero_ap=[int(T[2%v]),int(T[pow(2,-1,v)]),int(T[v-1])]
    print("q=%d max|S|=%.3f (builder %.3f) max|S|/q^1.5=%.3f  T at rho=2,1/2,-1: %s (Sidon: no 3-term progressions) ; builder B(t=1,2,4)=%s, derived bound 8"%(q,S.max(),B[q]['maxS'],S.max()/q**1.5,zero_ap,[round(B[q]['t%d'%t]['sumRhat_over_L2v'],3) for t in (1,2,4)]))
