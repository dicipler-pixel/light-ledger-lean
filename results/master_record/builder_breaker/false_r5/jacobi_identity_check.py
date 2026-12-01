# SCRIPT: JACOBI_IDENTITY_CHECK
# External check of the Jacobi-sum route to Var(T) <= q^2.5 (BUILD_FALSE_R5.md section 4.3), for prime q with v prime.
# Statement checked:
#   (A) T(rho) = #{x in F_{q^3} \ F_q : log(1-x) = rho log x}            (log in F_{q^3}^*/F_q^*, i.e. modulo v)
#   (B) v Var(T) = sum_rho T(rho)^2 - (q^3-q)^2 / v = (1/v) sum_{lambda != 0} sum_x K_lambda(x),
#       K_lambda(x) = sum_{x' not in F_q} e( lambda (a b' - a' b) / v ),  a = log x, b = log(1-x)   (exact)
#   (C) K_lambda(x) + (q - 2) = J(chi^{-lambda b}, chi^{lambda a}) has modulus exactly q^{3/2} for every lambda != 0, x
#   (D) hence Var(T) <= (v-1)(q^3-q)(q^{3/2} + q - 2) / v^2.
# Method: K_lambda(x) = Phat(-lambda b, lambda a), Phat = 2-D discrete Fourier transform of the histogram P[a', b'] of
# (log x', log(1-x')) over x' not in F_q; so every K value is computed exactly (floating point) with no shortcut.
import numpy as np, sys, math
for q in [int(a) for a in sys.argv[1:]]:
    v=q*q+q+1; Q=q**3
    for c0 in range(1,q):
        found=False
        for c1 in range(q):
            for c2 in range(q):
                a=(1,0,0); e=0; ok=True
                while True:
                    a=((a[2]*c0)%q,(a[0]+a[2]*c1)%q,(a[1]+a[2]*c2)%q); e+=1
                    if a==(1,0,0): break
                    if e>Q: ok=False; break
                if ok and e==Q-1: found=True; break
            if found: break
        if found: break
    logt=np.full(Q,-1,dtype=np.int64); a=(1,0,0)
    for i in range(Q-1):
        logt[a[0]+a[1]*q+a[2]*q*q]=i; a=((a[2]*c0)%q,(a[0]+a[2]*c1)%q,(a[1]+a[2]*c2)%q)
    codes=np.arange(Q); a0=codes%q; a1=(codes//q)%q; a2=codes//(q*q); sel=(a1!=0)|(a2!=0)
    x=codes[sel]; om=((1-a0[sel])%q)+((-a1[sel])%q)*q+((-a2[sel])%q)*q*q
    A=logt[x]%v; B=logt[om]%v
    inv=np.array([0]+[pow(i,v-2,v) for i in range(1,v)],dtype=np.int64)
    T=np.bincount((B*inv[A])%v,minlength=v)
    lhs=float((T.astype(float)**2).sum()-(Q-q)**2/v)
    P=np.zeros((v,v)); np.add.at(P,(A,B),1)
    Ph=np.fft.ifft2(P)*v*v          # Phat(s,t) = sum P e(+(s a' + t b')/v)
    tot=0.0+0.0j; dev=0.0
    for lam in range(1,v):
        K=Ph[(-lam*B)%v,(lam*A)%v]
        tot+=K.sum(); dev=max(dev,float(np.abs(np.abs(K+(q-2))-q**1.5).max()))
    rhs=tot/v
    var=lhs/v; bound=(v-1)*(Q-q)*(q**1.5+q-2)/v**2
    print("q=%d v=%d | v Var(T) = %.4f ; (1/v) sum K = %.4f %+.1ei ; | max over all (lambda,x) of | |J| - q^1.5 | = %.2e ; Var(T) = %.2f <= bound %.1f ; mean K over (lambda,x) = %.3f"%(
        q,v,lhs,rhs.real,rhs.imag,dev,var,bound,(tot.real)/((v-1)*(Q-q))),flush=True)
