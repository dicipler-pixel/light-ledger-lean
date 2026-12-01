# SCRIPT: RUNG3_THEOREM_CHECK
# Numerical check of every step of the Cauchy-Schwarz theorem for the third rung (BUILD_FALSE_R4.md section 2.2):
#   (i)   E3 - H3 = sum_{rho not 0,1} (T(rho) - Tbar') R(rho) / (v (v-1))      exact, H3 = hypergeometric value
#   (ii)  |E3/H3 - 1| <= sqrt(sum'(T - Tbar')^2) sqrt(sum R^2) / (Tbar' L(L-1)(L-2))            (Cauchy-Schwarz)
#   (iii) sum R^2 <= L^2 N2,  N2 = #{(x,y,x',y') in (-L,L)^4, all nonzero : x y' = x' y mod v}
#   (iv)  N2 <= L^2 [16 (ln L + 1) + 60.64 J],  J = floor(2 L^2 / v)                         (determinant-in-a-box count)
# so the fully explicit bound is eps_explicit = sqrt(sum'(T - Tbar')^2) * L^2 * sqrt(16(ln L+1) + 60.64 J) / (Tbar' L(L-1)(L-2)).
# Why this checks the theorem: each printed quantity is computed directly from its definition (T from the Singer set,
# R and N2 by brute force over the window), so any wrong step shows as a printed left side above its right side.
import numpy as np, subprocess, math, sys
BE='/home/claude/bb/false_r2/break_eye'
for q in [int(a) for a in sys.argv[1:]]:
    v=q*q+q+1; k=q+1
    D=np.array(subprocess.run([BE,'S',str(q),str(q),'1','dump','2'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    inv=np.zeros(v,dtype=np.int64); inv[1:]=[pow(i,v-2,v) for i in range(1,v)]
    T=np.zeros(v,dtype=np.int64)
    for d1 in D:
        e=(D-d1)%v; e=e[e!=0]; r=(e[None,:]*inv[e][:,None])%v; np.fill_diagonal(r,-1); r=r.ravel(); T+=np.bincount(r[r>=0],minlength=v)
    mask=np.ones(v,bool); mask[0]=mask[1]=False
    Tb=(q**3-q)/(v-2); dev2=float(((T[mask]-Tb)**2).sum())
    for t in (1,2,4):
        L=int(round(t*v/k)); xs=np.arange(-(L-1),L); X,Y=np.meshgrid(xs,xs,indexing='ij')
        w=L-(np.maximum(np.maximum(0,X),Y)-np.minimum(np.minimum(0,X),Y)); w=np.clip(w,0,None)
        ok=(X!=0)&(Y!=0)&(X!=Y)&(w>0)
        R=np.bincount((Y[ok]%v)*inv[X[ok]%v]%v,weights=w[ok],minlength=v)
        L3=L*(L-1)*(L-2); assert abs(R.sum()-L3)<1e-6
        E3=float((T*R).sum())/(v*(v-1)); H3=(q**3-q)*L3/(v*(v-1)*(v-2))
        actual=abs(E3/H3-1)
        identity_err=abs((E3-H3)-float(((T[mask]-Tb)*R[mask]).sum())/(v*(v-1)))/H3
        cs=math.sqrt(dev2)*math.sqrt(float((R**2).sum()))/(Tb*L3)
        nz=(X!=0)&(Y!=0); N=np.bincount((Y[nz]%v)*inv[X[nz]%v]%v,minlength=v); N2=float((N.astype(float)**2).sum())
        J=(2*L*L)//v; N2bound=L*L*(16*(math.log(L)+1)+60.64*J)
        expl=math.sqrt(dev2)*L*L*math.sqrt(16*(math.log(L)+1)+60.64*J)/(Tb*L3)
        print("q=%d t=%d L=%d J=%d | actual %.2e (identity residual %.1e) | Cauchy-Schwarz %.3f | sum R^2 <= L^2 N2: %s | N2 %.3e <= bound %.3e: %s | explicit bound %.3f"%(
            q,t,L,J,actual,identity_err,cs,bool((R**2).sum()<=L*L*N2),N2,N2bound,N2<=N2bound,expl),flush=True)
