# SCRIPT: FIXED_POINT_LAWS
# Exact and statistical laws at the multiplier fixed point 0 of a p-invariant dense Sidon set D' (p D' = D').
# Families: Singer (S) and Bose-Chowla (B) from break_eye (dump mode gives the invariant translate D').
# Readings per image u*D' (signed representatives in (-v/2, v/2)), for a random sample of images:
#  (B) p = 2, dual flow, exact: outer gap beyond the right wall b equals min(b, 2*O_A), O_A = outer gap beyond the
#      right wall (v+b)/2 of the antipodal gap; same on the left. Count violations (should be 0).
#  (C) p = 2, bubble doubling, exact count: marks in the open arc (b, 2b) other than none-even = marks of D' in
#      ((v+b)/2, v/2 + b); and Delta E = E(-2a,2b) - E(-a,b) against the prediction (a+b)/(2q) - 2 - N_L - N_R.
#      General p: expansion (-a,b) -> (-pa,pb); predicted drift (p-1)(a+b)/mu*(1/2-(p-1)/p) - 2.
#  (A) general p: the one-sided distances R_j, L_j from the p-1 points j v/p to the nearest mark: means (model 1 mean gap)
#      and correlations (model 0); b = p*min_j R_j holds by construction.
#  (D) compound Poisson: dispersion index Var/mean of the count of marks in (0, y], y = 4, 8, 16 mean gaps, at the fixed
#      point (model (p+1)/(p-1)) and at a generic point (the point v/3 rounded, model about 1).
import numpy as np, subprocess, math, sys, json
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return p,m
rng=np.random.default_rng(7)
for spec in sys.argv[1:]:
    fam,q=spec[0],int(spec[1:]); p,m=pp(q)
    v=q*q+q+1 if fam=='S' else q*q-1
    D=np.array(subprocess.run(['./break_eye',fam,str(q),str(p),str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    k=len(D); mu=v/k
    assert set(((p*D)%v).tolist())==set(D.tolist()) and 0 not in set(D.tolist())
    us=[int(u) for u in rng.integers(1,v,6000) if math.gcd(int(u),v)==1][:3000]
    viol=0; tot=0; cviol=0; dE=[]; dEpred=[]; G0s=[]; Rs=[]; Ls=[]
    cnt0={4:[],8:[],16:[]}; cntg={4:[],8:[],16:[]}
    for u in us:
        x=np.sort((u*D)%v); y=np.where(x>v//2,x-v,x); y=np.sort(y)
        pos=y[y>0]; neg=-y[y<0][::-1]          # neg: distances of left marks, increasing
        b=int(pos[0]); a=int(neg[0]); G0s.append((a+b)/mu)
        for yy in (4,8,16): cnt0[yy].append(int((pos<=yy*mu).sum()))
        z=v//3; cntg_vals=x[(x>z)&(x<=z+16*mu)]
        for yy in (4,8,16): cntg[yy].append(int((cntg_vals<=z+yy*mu).sum()))
        if p==2:
            for side,(w,arr) in enumerate(((b,pos),(a,neg))):
                Ob=int(arr[1]-arr[0])
                # antipodal wall on this side: right side wall (v+b)/2, outward = increasing; left side mirror
                if side==0: A=(v+b)//2; xs=x[x>A]; OA=int(xs[0]-A) if len(xs) else int(x[0]+v-A)
                else:       A=(v-a)//2; xs=x[x<A]; OA=int(A-xs[-1]) if len(xs) else int(A-(x[-1]-v))
                tot+=1
                if Ob!=min(w,2*OA): viol+=1
            # bubble doubling (-a,b) -> (-2a,2b)
            if 2*a<v//2 and 2*b<v//2:
                NR=int(((pos>b)&(pos<2*b)).sum()); NL=int(((neg>a)&(neg<2*a)).sum())
                NRa=int(((x>(v+b)//2)&(x<(v+2*b)//2+1)&(x<(v//2+b+1))).sum())
                A_R=int(((x>(v+b)/2)&(x<v/2+b)).sum())
                if NR!=A_R: cviol+=1
                L0=a+b-1; L1=2*a+2*b-1; m1=NR+NL+2
                E0=k-0-math.sqrt(v-L0); E1=k-m1-math.sqrt(v-L1)
                dE.append(E1-E0); dEpred.append((a+b)/(2*q)-2-NR-NL)
        else:
            if p*a<v//2 and p*b<v//2:
                NR=int(((pos>b)&(pos<p*b)).sum()); NL=int(((neg>a)&(neg<p*a)).sum()); m1=NR+NL+2
                E0=k-math.sqrt(v-(a+b-1)); E1=k-m1-math.sqrt(v-(p*a+p*b-1)); dE.append(E1-E0)
        # (A) one-sided distances from j v/p
        rj=[];lj=[]
        for j in range(1,p):
            zj=j*v/p; r=x[x>zj]; l=x[x<zj]
            rj.append(((r[0] if len(r) else x[0]+v)-zj)/mu); lj.append((zj-(l[-1] if len(l) else x[-1]-v))/mu)
        Rs.append(rj); Ls.append(lj)
    G0s=np.array(G0s); dE=np.array(dE); Rs=np.array(Rs); Ls=np.array(Ls)
    big=G0s>=8
    res=dict(fam=fam,q=q,p=p,images=len(us),G0_mean=G0s.mean(),pred_G0=2*p/(p-1),
             Rj_mean=Rs.mean(),Lj_mean=Ls.mean(),
             corr_RL=float(np.corrcoef(Rs[:,0],Ls[:,0])[0,1]),
             corr_Rj=(float(np.corrcoef(Rs[:,0],Rs[:,1])[0,1]) if p>2 else None),
             disp_fixed={yy:float(np.var(cnt0[yy])/np.mean(cnt0[yy])) for yy in cnt0},
             disp_generic={yy:float(np.var(cntg[yy])/np.mean(cntg[yy])) for yy in cntg},
             pred_disp=(p+1)/(p-1))
    if p==2:
        res.update(dual_flow_checked=tot,dual_flow_violations=viol,count_identity_violations=cviol,
                   dE_mean=float(dE.mean()),dE_identity_maxerr=float(np.max(np.abs(dE-np.array(dEpred)))),
                   dE_mean_bigG0=float(dE[big[:len(dE)]].mean()) if big[:len(dE)].any() else None,
                   dE_share_positive=float((dE>0).mean()))
    else:
        res.update(dE_mean=float(dE.mean()),dE_pred_mean=float(np.mean([(p-1)*g*(0.5-(p-1)/p)-2 for g in G0s[:len(dE)]])),dE_share_positive=float((dE>0).mean()))
    print(json.dumps({a:(round(b_,4) if isinstance(b_,float) else b_) for a,b_ in res.items()}),flush=True)
