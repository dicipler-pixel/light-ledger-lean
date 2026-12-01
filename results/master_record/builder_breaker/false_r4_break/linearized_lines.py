# SCRIPT: LINEARIZED_LINES
# Attack on "Var(T) = o(q^2/ln q)" at prime powers. Mechanism under test: on the ratio lines rho = p^j
# (j = 1..3m-1) and their anharmonic images, the defining equation 1 - x in F_q* x^(p^j) is LINEARIZED
# (c x^(p^j) + x = 1, an affine F_p-linear equation), so T there is a sum of powers of p, not a sum of
# near-independent terms. If those few lines carry large deviations, Var(T) gets an extra term that does not
# average out. For each q (v prime): T over all residues; T and its deviation on the special lines;
# Var/(3mq) with and without the special lines; and the dispersion of T/(3m) on the remaining lines
# (lumped Poisson predicts 1). Also low base-p digit-sum lines (digit sum 2, i.e. rho = p^i + p^j).
import numpy as np, subprocess, sys, json
BE='/home/claude/bb/false_r2/break_eye'
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return p,m
def Tcount(q):
    p,m=pp(q); v=q*q+q+1
    D=np.array(subprocess.run([BE,'S',str(q),str(p),str(m),'dump','2'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    inv=np.zeros(v,dtype=np.int64)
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
    inv[pw]=pw[(-np.arange(v-1))%(v-1)]
    T=np.zeros(v,dtype=np.int64)
    for d1 in D:
        e=(D-d1)%v; e=e[e!=0]
        rho=(e[None,:]*inv[e][:,None])%v
        np.fill_diagonal(rho,-1); r=rho.ravel(); T+=np.bincount(r[r>=0],minlength=v)
    return p,m,v,T
def s3(r,v):
    out=set()
    for z in (r,):
        a=z%v
        if a in (0,1): continue
        ia=pow(a,-1,v); b=(1-a)%v; ib=pow(b,-1,v)
        out|={a,ia,b,ib,(a-1)*ia%v,a*pow((a-1)%v,-1,v)%v}
    return out
if __name__=="__main__":
 for q in [int(z) for z in sys.argv[1:]]:
     p,m,v,T=Tcount(q); k=q+1
     Tbar=(q**3-q)/(v-2)
     special=set()
     for j in range(1,3*m):
         special|=s3(pow(p,j,v),v); special|=s3((-pow(p,j,v))%v,v)
     special-={0,1}
     sp=np.array(sorted(special)); mask=np.ones(v,bool); mask[[0,1]]=False
     rest=mask.copy(); rest[sp]=False
     var_all=float(((T[mask]-Tbar)**2).sum()/v); var_rest=float(((T[rest]-Tbar)**2).sum()/v)
     sp_dev=sorted(((int(T[r]),int(r)) for r in sp),reverse=True)[:6]
     disp=float(((T[rest]/(3*m)).var())/((T[rest]/(3*m)).mean()))
     # digit-sum-2 lines rho = p^i + p^j (and S3 images), i<j<3m
     ds2=set()
     for i in range(3*m):
         for j in range(i,3*m):
             ds2|=s3((pow(p,i,v)+pow(p,j,v))%v,v)
     ds2-=special|{0,1}; d2=np.array(sorted(ds2))
     row=dict(q=q,p=p,m=m,v=v,Tbar=round(Tbar,2),var_over_3mq=round(var_all/(3*m*q),4),
              var_without_special_over_3mq=round(var_rest/(3*m*q),4),n_special=len(sp),
              special_share_of_var=round(1-var_rest/var_all,4),top_special_T=sp_dev,
              special_rms_dev_over_Tbar=round(float(np.sqrt(((T[sp]-Tbar)**2).mean()))/Tbar,3),
              dispersion_T_over_3m_rest=round(disp,4),
              digitsum2_lines=len(d2),digitsum2_rms_dev_over_sqrt3mTbar=round(float(np.sqrt(((T[d2]-Tbar)**2).mean()/(3*m*Tbar))),3) if len(d2) else None)
     print(json.dumps(row),flush=True)
