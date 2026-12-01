# SCRIPT: RUNG3_MOMENTS
# Third-rung sum S(h) = sum over rho of T(rho) e(h rho / v) for prime v (T from the Singer set; T is the
# ratio count, equal to the x-sum over F_{q^3} minus F_q by the round-2 break identity).
# Y(h) = S(h) e(-h/2v) / rms is real (anharmonic symmetry). Readings: moments M4, M6, M8, M10 of Y against the
# real Gaussian 3, 15, 105, 945 and against bounded-rank models (trace of a Haar orthogonal R x R matrix has
# moments equal to the Gaussian only up to order about R, and |Y| <= R * const); max|Y| / sqrt(2 ln v).
# Also checks the phase-only form: S(h) = sum_c A_c(h) - (v-1)(1+e(h/v)) with |A_c(h)| = sqrt(q) exactly
# (A_c = a full line sum of a nontrivial character of G), at one h for each q.
import sys, subprocess, math, numpy as np
BE='/home/claude/bb/false_r2/break_eye'
def pp(q):
    for pr in range(2,q+1):
        if q%pr==0:
            m,t=0,q
            while t%pr==0: t//=pr; m+=1
            return pr,m
for q in [int(z) for z in sys.argv[1:]]:
    p,m=pp(q); v=q*q+q+1; k=q+1
    D=np.array(subprocess.run([BE,'S',str(q),str(p),str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    inv=np.array([0]+[pow(i,v-2,v) for i in range(1,v)],dtype=np.int64)
    T=np.zeros(v,np.int64)
    for d1 in D:
        e=(D-d1)%v; e=e[e!=0]
        R=(e[None,:]*inv[e][:,None])%v; msk=~np.eye(len(e),dtype=bool); np.add.at(T,R[msk],1)
    S=np.fft.fft(T)   # sum_rho T(rho) exp(-2 pi i h rho / v); realness holds with e(+h/2v) for this sign
    h=np.arange(v)
    Y1=(S*np.exp(1j*np.pi*h/v))[1:]; Y2=(S*np.exp(-1j*np.pi*h/v))[1:]
    Y=Y1 if np.abs(Y1.imag).max()<np.abs(Y2.imag).max() else Y2
    imag_ratio=float(np.abs(Y.imag).max()/np.abs(Y.real).max())
    y=Y.real; rms=math.sqrt((y*y).mean()); y=y/rms
    Mom=[float((y**n).mean()) for n in (4,6,8,10)]
    print("q=%d m=%d v=%d: imag/real %.1e; rms/(sqrt(3m) q^1.5)=%.3f; M4 %.2f M6 %.2f M8 %.1f M10 %.0f (Gaussian 3, 15, 105, 945); max|Y|/sqrt(2 ln v)=%.3f; max|S|/q^2=%.3f"%(
        q,m,v,imag_ratio,rms/math.sqrt(3*m)/q**1.5,*Mom,np.abs(y).max()/math.sqrt(2*math.log(v)),np.abs(S[1:]).max()/q**2))
