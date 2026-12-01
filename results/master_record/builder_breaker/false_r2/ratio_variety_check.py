# SCRIPT: RATIO_VARIETY_CHECK
# Third rung, Deligne-Katz question. For fixed rho, T(rho) is the point count of V_rho = {(x,y,z) on the line l, distinct:
# z/x = (y/x)^rho in G = F_{q^3}^*/F_q^*}. Over F_q (Weil restriction) y -> y^rho has degree s_q(rho) = sum of base-q digits
# of rho (y^rho = y^{r0} (y^q)^{r1} (y^{q^2})^{r2}), so the complexity of V_rho is unbounded in q. Check what the counts
# actually do: deviation |T(rho) - mean| against (i) the degree proxy min over the 6 anharmonic images of s_q(rho),
# (ii) small-height ratios rho = a/b, |a|,|b| <= 6 (low-complexity varieties).
import numpy as np, subprocess, math, sys
for q in [int(a) for a in sys.argv[1:]]:
    v=q*q+q+1; k=q+1
    D=np.array(subprocess.run(['./break_eye','S',str(q),str(q),'1','dump','2'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    inv=np.zeros(v,dtype=np.int64); inv[1:]=[pow(i,v-2,v) for i in range(1,v)]
    T=np.zeros(v,dtype=np.int64)
    for d1 in D:
        e=(D-d1)%v; e=e[e!=0]; rho=(e[None,:]*inv[e][:,None])%v; np.fill_diagonal(rho,-1); r=rho.ravel(); T+=np.bincount(r[r>=0],minlength=v)
    Tbar=k*(k-1)*(k-2)/(v-2); dev=np.abs(T-Tbar)
    rr=np.arange(v); digit=lambda x:(x%q)+((x//q)%q)+(x//(q*q))
    imgs=[rr,(1-rr)%v,inv,inv[(1-rr)%v],(1-inv)%v,inv[(1-inv)%v]]
    deg=np.min(np.stack([digit(im) for im in imgs]),axis=0)
    print("q=%d mean T %.1f, rms deviation %.1f (lumped-Poisson prediction sqrt(3 Tbar) = %.1f)"%(q,Tbar,math.sqrt(((T[2:]-Tbar)**2).mean()),math.sqrt(3*Tbar)))
    for lo,hi in ((0,8),(8,q//4),(q//4,q),(q,2*q),(2*q,4*q)):
        sel=(deg>=lo)&(deg<hi)&(rr>1)
        if sel.sum(): print("   degree proxy in [%d,%d): %6d ratios, rms deviation %.1f"%(lo,hi,sel.sum(),math.sqrt(((T[sel]-Tbar)**2).mean())))
    sm=[]
    for a in range(-6,7):
        for b in range(1,7):
            if a==0 or math.gcd(abs(a),b)!=1: continue
            rho=a*pow(b,-1,v)%v
            if rho in (0,1): continue
            sm.append((a,b,int(T[rho])))
    print("   small-height ratios a/b: T values", " ".join("%d/%d:%d"%x for x in sm[:40]))
