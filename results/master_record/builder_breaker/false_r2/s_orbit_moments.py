# SCRIPT: S_ORBIT_MOMENTS
# Third rung of T1: the sum S(h) = sum_rho T(rho) e(h rho / v), T(rho) = #{distinct d1,d2,d3 in D : d3-d1 = rho(d2-d1)}.
# Checks, all for prime v = q^2+q+1 (q prime or prime power), Singer sets from break_eye (own construction):
#  (1) Frobenius lumping (derived): the multiplier p maps a triple to a triple with the same ratio, and its orbits on
#      ordered triples have size 3m (q = p^m), so T(rho) is a sum of orbit sizes: report the share of T values divisible by 3m.
#  (2) Anharmonic symmetry (derived): T(rho) = T(1-rho) = T(1/rho) (relabelling the three points).
#  (3) Prediction (heuristic, lumped Poisson): rms_{h!=0}|S(h)| = sqrt(3m) q^1.5 (1+o(1)); report rms/(sqrt(3m) q^1.5).
#  (4) Normalised moments of S over h != 0: M4 = <|S|^4>/<|S|^2>^2 (complex Gaussian: 2), M6 = <|S|^6>/<|S|^2>^3 (6),
#      and max|S| / (rms sqrt(ln v)) (Gaussian extreme: about 1 to 1.2), and max|S|/q^2 (target: goes to 0).
#  (5) Is |S| constant along the multiplier orbit h, ph, p^2 h, ...?  (spread of |S| on orbits)
import numpy as np, subprocess, math, sys, json
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return p,m
out=open('s_orbit_moments.jsonl','a')
for q in [int(a) for a in sys.argv[1:]]:
    p,m=pp(q); v=q*q+q+1; k=q+1
    D=np.array(subprocess.run(['./break_eye','S',str(q),str(p),str(m),'dump','2'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    inv=np.ones(v,dtype=np.int64); inv[0]=0
    # modular inverses by power table of a primitive root would be faster; use pow per element (v <= 460k)
    inv[1:]=np.array([pow(int(i),v-2,v) for i in range(1,v)],dtype=np.int64)
    T=np.zeros(v,dtype=np.int64)
    for d1 in D:
        e=(D-d1)%v; e=e[e!=0]
        rho=(e[None,:]*inv[e][:,None])%v
        np.fill_diagonal(rho,-1)
        r=rho.ravel(); r=r[r>=0]
        T+=np.bincount(r,minlength=v)
    assert T.sum()==k*(k-1)*(k-2)
    lump=float(np.mean(T[T>0]%(3*m)==0))
    rr=np.arange(v); one_minus=(1-rr)%v
    anh=bool(np.all(T==T[one_minus]) and np.all(T[1:]==T[inv[1:]]))
    S=np.fft.fft(T.astype(float))[1:]; A=np.abs(S)
    rms=math.sqrt((A**2).mean()); M4=(A**4).mean()/(A**2).mean()**2; M6=(A**6).mean()/(A**2).mean()**3
    # orbit spread of |S| along h -> p h
    ordp=1; t=p%v
    while t!=1: t=t*p%v; ordp+=1
    Afull=np.abs(np.fft.fft(T.astype(float))); spread=0.0; h=1; seen=np.zeros(v,bool)
    for h in range(1,v):
        if seen[h]: continue
        orb=[]; w=h
        for j in range(ordp): orb.append(w); seen[w]=True; w=w*p%v
        vals=Afull[orb]; spread=max(spread,(vals.max()-vals.min())/vals.max())
    row=dict(q=q,p=p,m=m,v=v,lump_share=lump,anharmonic=anh,rms_over_q15=rms/q**1.5,rms_over_pred=rms/(math.sqrt(3*m)*q**1.5),
             M4=M4,M6=M6,max_over_rms_sqrtlnv=A.max()/(rms*math.sqrt(math.log(v))),max_over_q15=A.max()/q**1.5,max_over_q2=A.max()/q**2,
             orbit_spread=spread)
    print(json.dumps({a:(round(b,4) if isinstance(b,float) else b) for a,b in row.items()}),flush=True); out.write(json.dumps(row)+'\n'); out.flush()
