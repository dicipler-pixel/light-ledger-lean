# SCRIPT: RUNG3_HOLDER
# Re-derivation check of the round-3 claim "the third rung is decided at moment order 6 exactly".
# The rung is a statement about E3 - main = (1/v) sum_{h!=0} S(h) conj(Rhat(h)) relative to main = (1/v) S(0) Rhat(0)
# (S = transform of the ratio count T, Rhat = transform of the window weight R_L; identity of round 1).
# Round 3 bounds it by max|S| * ||Rhat||_1 and then max|S| by Hoelder in h, which needs order 6. But Hoelder can be
# applied to the PAIRING directly: |sum S conj(Rhat)| <= ||S||_{2n} ||Rhat||_{2n/(2n-1)}, and ||Rhat||_{4/3} <=
# ||Rhat||_1^{1/2} ||Rhat||_2^{1/2} with ||Rhat||_1 <= 8 L^2 v (round-1, derived). Prediction (derived, written before
# the run): order 2 (Cauchy-Schwarz) does NOT vanish (small-height ratios give sum_h |Rhat|^2 ~ v L^5), order 4
# vanishes like q^(-1/4) t^(-3/4), order 6 like q^(-1/3), sup like q^(-1/2) sqrt(ln v).
# Readings per q and t: the actual relative error and the four bounds, all divided by the main term.
import numpy as np, subprocess, math, sys
BE='/home/claude/bb/false_r2/break_eye'
for q in [int(a) for a in sys.argv[1:]]:
    v=q*q+q+1; k=q+1
    D=np.array(subprocess.run([BE,'S',str(q),str(q),'1','dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    inv=np.zeros(v,dtype=np.int64); inv[1:]=[pow(i,v-2,v) for i in range(1,v)]
    T=np.zeros(v,dtype=np.int64)
    for d1 in D:
        e=(D-d1)%v; e=e[e!=0]; rho=(e[None,:]*inv[e][:,None])%v; np.fill_diagonal(rho,-1); r=rho.ravel(); T+=np.bincount(r[r>=0],minlength=v)
    S=np.fft.fft(T.astype(float))
    for t in (1,2,4):
        L=int(round(t*v/k)); xs=np.arange(-(L-1),L); X,Y=np.meshgrid(xs,xs,indexing='ij')
        w=L-(np.maximum(np.maximum(0,X),Y)-np.minimum(np.minimum(0,X),Y)); w=np.clip(w,0,None)
        ok=(X!=0)&(Y!=0)&(X!=Y)&(w>0)
        rho=(Y[ok]%v)*inv[X[ok]%v]%v
        R=np.bincount(rho,weights=w[ok],minlength=v)
        Rh=np.fft.fft(R)
        main=abs(S[0]*Rh[0]); Sz=S[1:]; Rz=Rh[1:]
        actual=abs((Sz*np.conj(Rz)).sum())/main
        n=lambda f,pw: (np.abs(f)**pw).sum()**(1/pw)
        b2=n(Sz,2)*n(Rz,2)/main; b4=n(Sz,4)*n(Rz,4/3)/main; b6=n(Sz,6)*n(Rz,6/5)/main; binf=np.abs(Sz).max()*np.abs(Rz).sum()/main
        print("q=%d t=%d L=%d | actual %.2e | Cauchy-Schwarz (order 2) %.3f | order 4 %.3f | order 6 %.3f | sup x L1 %.3f | sum_h|Rhat|^2/(v L^5) %.3f"%(
            q,t,L,actual,b2,b4,b6,binf,(np.abs(Rz)**2).sum()/(v*L**5)),flush=True)
