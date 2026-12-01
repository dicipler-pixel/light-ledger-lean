import numpy as np
from fast import basis_forms, build_GH, lh_nnls, make_P
from lib import nnls_res, Eexact
# cross-check fast evaluator against lib.nnls_res on random mixtures
rng = np.random.default_rng(1)
for m in (4,5,6):
    for L in (1,2,3):
        N=L*m
        G,h = basis_forms(m,N); Pm = make_P(m)
        for _ in range(3):
            R = 3
            s = rng.random(R)*0.5; t = rng.random(R)*0.5
            for i in range(R):
                if s[i]+t[i] > 0.5: s[i]*=0.5/(s[i]+t[i]); t[i]*=0.5/(s[i]+t[i])
            lam = rng.random(R); lam/=lam.sum()
            terms=[(lam[i],s[i],t[i]) for i in range(R)]
            Gt,ht,P = build_GH(G,h,terms,Pm)
            mu,res = lh_nnls(Gt,ht,N)
            # reference kernels
            if m%2==1:
                ks=[(s[i],t[i],1-2*s[i]-2*t[i],t[i],s[i]) for i in range(R)]
            else:
                ks=[(s[i],t[i],0.5-s[i]-t[i],0.5-s[i]-t[i],t[i],s[i]) for i in range(R)]
            _,resref = nnls_res(m,N,ks,list(lam))
            print(f"m={m} L={L} res_fast={res:.9f} res_ref={resref:.9f} diff={abs(res-resref):.2e} P={P:.6f}")
