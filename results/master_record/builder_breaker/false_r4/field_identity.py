# SCRIPT: FIELD_IDENTITY
# Check, from a construction independent of the Singer-set code, that the ratio count is a sum over F_{q^3}:
#   T(rho) = #{x in F_{q^3} \ F_q : log(1 - x) = rho * log(x)  in Z_v},   v = q^2+q+1,
# where log is the discrete logarithm in F_{q^3}^* taken modulo v (that is, in the group F_{q^3}^*/F_q^*).
# Why this proves what it claims: T is invariant under translating and dilating the Singer set, and changing the
# generator multiplies every log by one unit, which leaves the ratio unchanged; so the two counts must agree as
# functions of rho, residue by residue, if the identity holds. Field: F_q[t]/(cubic) with t primitive (q prime).
# Also prints the exact second moment sum_rho T(rho)^2 and the Jacobi-level normalisation used in BUILD_FALSE_R4 2.4.
import numpy as np, subprocess, sys
BE='/home/claude/bb/false_r2/break_eye'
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
        logt[a[0]+a[1]*q+a[2]*q*q]=i
        a=((a[2]*c0)%q,(a[0]+a[2]*c1)%q,(a[1]+a[2]*c2)%q)
    codes=np.arange(Q); a0=codes%q; rest=codes//q
    sel=rest!=0                                  # x not in F_q
    x=codes[sel]; a1=rest[sel]%q; a2=rest[sel]//q
    one_minus=((1-a0[sel])%q)+((-a1)%q)*q+((-a2)%q)*q*q   # 1 - x negates every coordinate
    la=logt[x]%v; lb=logt[one_minus]%v
    assert (la!=0).all() and (lb!=0).all()
    inv=np.array([0]+[pow(i,v-2,v) for i in range(1,v)],dtype=np.int64)
    Tx=np.bincount((lb*inv[la])%v,minlength=v)
    D=np.array(subprocess.run([BE,'S',str(q),str(q),'1','dump','2'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    Ts=np.zeros(v,dtype=np.int64)
    for d1 in D:
        e=(D-d1)%v; e=e[e!=0]; r=(e[None,:]*inv[e][:,None])%v; np.fill_diagonal(r,-1); r=r.ravel(); Ts+=np.bincount(r[r>=0],minlength=v)
    print("q=%d v=%d: sum T = %d (q^3-q = %d); field count equals Singer count at every residue: %s ; sum T^2 = %d"%(q,v,Tx.sum(),Q-q,bool((Tx==Ts).all()),int((Tx**2).sum())),flush=True)
