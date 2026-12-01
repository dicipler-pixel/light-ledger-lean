# SCRIPT: THEOREM_J_SCRATCH
# Theorem J (round-5 build, section 4.3) re-derived and checked from scratch at the PRIME POWERS q = 8 and 27
# (v = 73, 757 prime), which the builder's check did not cover. Own field code: F_{q^3} = F_p[t]/(f), deg f = 3m,
# f primitive; F_q = {x : x^q = x}; G = F_{q^3}*/F_q*, log x = (exponent of x) mod v.
# Checks: (1) T(rho) = #{x not in F_q : log(1-x) = rho log x} equals the Singer ratio count of break_eye's Singer set;
# (2) sum T^2 - (q^3-q)^2/v = (1/v) sum_{lambda != 0} sum_x K_lambda(x), K from the 2-D Fourier transform of the
#     histogram of (log x', log(1-x')); (3) |K_lambda(x) + (q-2)| = q^(3/2) for EVERY lambda != 0 and every x;
# (4) Var(T) <= (v-1)(q^3-q)(q^(3/2)+q-2)/v^2.
import numpy as np, itertools, subprocess, sys
BE='/home/claude/bb/false_r2/break_eye'
def field(p,n):
    N=p**n-1
    def fac(x):
        f=set(); d=2
        while d*d<=x:
            while x%d==0: f.add(d); x//=d
            d+=1
        if x>1: f.add(x)
        return f
    pf=fac(N)
    for coeffs in itertools.product(range(p),repeat=n):
        if coeffs[0]==0: continue
        # t^n = sum coeffs[i] t^i ; generate powers of t
        cur=[1]+[0]*(n-1); enc={}; order=None; ok=True
        el=[]
        for e in range(N):
            key=tuple(cur)
            if key in enc: ok=False; break
            enc[key]=e; el.append(key)
            top=cur[-1]; cur=[0]+cur[:-1]
            cur=[(cur[i]+top*coeffs[i])%p for i in range(n)]
        if ok and cur==[1]+[0]*(n-1): return enc,el
    raise SystemExit('no primitive polynomial')
for q,p,m in ((8,2,3),(27,3,3)):
    n=3*m; v=q*q+q+1
    enc,el=field(p,n)
    one=tuple([1]+[0]*(n-1))
    Fq=set(e for e in range(q**3-1) if e%v==0)          # exponents of F_q* elements
    a=[];b=[]
    for e,x in enumerate(el):
        if e%v==0: continue                              # x in F_q*
        y=tuple(((1 if i==0 else 0)-x[i])%p for i in range(n))
        if all(c==0 for c in y): continue
        f=enc[y]
        a.append(e%v); b.append(f%v)
    a=np.array(a); b=np.array(b); assert len(a)==q**3-q and (b!=0).all() and (a!=0).all()
    inv=np.array([0]+[pow(i,v-2,v) for i in range(1,v)])
    T=np.bincount(b*inv[a]%v,minlength=v)
    # Singer ratio count from break_eye
    D=np.array(subprocess.run([BE,'S',str(q),str(p),str(m),'dump','2'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    Ts=np.zeros(v,np.int64)
    for d1 in D:
        e_=(D-d1)%v; e_=e_[e_!=0]; R=(e_[None,:]*inv[e_][:,None])%v; np.fill_diagonal(R,-1); r=R.ravel(); Ts+=np.bincount(r[r>=0],minlength=v)
    same=bool((T==Ts).all())
    # 2-D transform: Hhat(s,t) = sum_x' e((s a' + t b')/v)
    H=np.zeros((v,v)); np.add.at(H,(a,b),1)
    Hh=np.fft.ifft2(H)*v*v            # sum_x' exp(+2 pi i (s a' + t b')/v)
    lam=np.arange(1,v)
    S=0.0; worst=0.0
    for ax,bx in zip(a,b):
        K=Hh[(-lam*bx)%v,(lam*ax)%v]
        S+=K.sum().real
        worst=max(worst,float(np.abs(np.abs(K+(q-2))-q**1.5).max()))
    vvar=float((T.astype(float)**2).sum()-(q**3-q)**2/v)
    bound=(v-1)*(q**3-q)*(q**1.5+q-2)/v**2
    print("q=%d (p=%d, m=%d, v=%d): T equals the Singer ratio count at every residue: %s ; v*Var %.6f vs (1/v) sum K %.6f ; max over all (lambda,x) of | |K+q-2| - q^1.5 | = %.2e ; Var %.4f <= bound %.2f ; mean K %.4f"%(
        q,p,m,v,same,vvar,S/v,worst,vvar/v,bound,S/((v-1)*(q**3-q))))
