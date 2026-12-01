# SCRIPT: VAR_SWEEP
# Third rung of T1 as an energy statement. For every order q with v = q^2+q+1 prime (q a prime or prime power, q = p^m),
# build the Singer set (round-2 break_eye, own construction, Sidon checked from the definition), the ratio count
# T(rho) = #{distinct d1,d2,d3 in D : d3 - d1 = rho (d2 - d1)} over all v residues, and print:
#   Var(T) / (3 m q)  with Var(T) = (1/v) sum_rho (T(rho) - Tbar)^2, Tbar = (q^3 - q)/v   [measured target ratio 1]
#   Var(T) / q^2      [the rung needs Var(T) = o(q^2 / ln q)]
#   Var(T) / q^2.5    [the Jacobi-sum (Weil) bound derived in BUILD_FALSE_R4.md section 2.4 gives Var(T) <= q^2.5 (1 + o(1))]
# One JSON line per q in var_sweep.jsonl, appended as each q finishes.
import numpy as np, subprocess, math, sys, json, time
BE='/home/claude/bb/false_r2/break_eye'
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return p,m
out=open('var_sweep.jsonl','a')
for q in [int(a) for a in sys.argv[1:]]:
    t0=time.time(); p,m=pp(q); v=q*q+q+1; k=q+1
    D=np.array(subprocess.run([BE,'S',str(q),str(p),str(m),'dump','2'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    assert len(D)==k
    # modular inverses through a primitive root table (v prime)
    fac=[]; n=v-1; d=2
    while d*d<=n:
        if n%d==0:
            fac.append(d)
            while n%d==0: n//=d
        d+=1
    if n>1: fac.append(n)
    g=next(g for g in range(2,v) if all(pow(g,(v-1)//f,v)!=1 for f in fac))
    pw=np.empty(v-1,dtype=np.int64); x=1
    for i in range(v-1): pw[i]=x; x=x*g%v
    inv=np.zeros(v,dtype=np.int64); inv[pw]=pw[(-np.arange(v-1))%(v-1)]
    T=np.zeros(v,dtype=np.int64)
    for d1 in D:
        e=(D-d1)%v; e=e[e!=0]
        rho=(e[None,:]*inv[e][:,None])%v
        np.fill_diagonal(rho,-1); r=rho.ravel(); T+=np.bincount(r[r>=0],minlength=v)
    assert T.sum()==q**3-q
    Tbar=(q**3-q)/v; var=float(((T-Tbar)**2).sum()/v)
    row=dict(q=q,p=p,m=m,v=v,var=var,var_over_3mq=var/(3*m*q),var_over_q2=var/q**2,var_over_q25=var/q**2.5,
             zeros_at_2_half_minus1=[int(T[2]),int(T[pow(2,-1,v)]),int(T[v-1])],seconds=round(time.time()-t0,1))
    print(json.dumps(row),flush=True); out.write(json.dumps(row)+'\n'); out.flush()
