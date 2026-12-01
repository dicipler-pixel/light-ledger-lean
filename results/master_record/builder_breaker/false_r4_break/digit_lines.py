# SCRIPT: DIGIT_LINES
# Mechanism for the prime-power excess in Var(T)/(3mq) (q = 512: 1.037, q = 1331: 1.053).
# Lines rho whose base-p digit sum (as an exponent, rho = sum of s powers p^i, any of the six anharmonic images)
# is small are low-degree curves 1 - x in F_q* x^rho over F_q; they can carry structured deviations of size ~ Tbar.
# For digit sums s = 2 and 3: number of lines, rms and max deviation, max T, and their share of v*Var(T);
# then Var/(3mq) and the dispersion of T/(3m) with digit-sum <= 3 lines removed. Primes q are the control
# (for prime q the lines rho = q^i + q^j are only 15 lines, including the progression zeros).
import numpy as np, sys, json, itertools
sys.path.insert(0,'.')
from linearized_lines import Tcount, s3   # reuses the T computation (Singer set from break_eye dump seed 2)
for q in [int(z) for z in sys.argv[1:]]:
    p,m,v,T=Tcount(q); Tbar=(q**3-q)/(v-2)
    mask=np.ones(v,bool); mask[[0,1]]=False
    tot=float(((T[mask]-Tbar)**2).sum())
    seen=set(); row=dict(q=q,p=p,m=m,var_over_3mq=round(tot/v/(3*m*q),4))
    for s in (1,2,3):
        L=set()
        for comb in itertools.combinations_with_replacement(range(3*m),s):
            r=sum(pow(p,i,v) for i in comb)%v
            L|=s3(r,v); L|=s3((-r)%v,v)
        L-=seen|{0,1}; seen|=L
        arr=np.array(sorted(L)); dev=T[arr]-Tbar
        row['s%d'%s]=dict(lines=len(arr),rms_dev_over_Tbar=round(float(np.sqrt((dev**2).mean()))/Tbar,3),max_T_over_Tbar=round(float(T[arr].max())/Tbar,3),
                         zero_lines=int((T[arr]==0).sum()),share_of_vVar=round(float((dev**2).sum())/tot,4))
    rest=mask.copy(); rest[np.array(sorted(seen))]=False
    row['var_over_3mq_without_digitsum_le3']=round(float(((T[rest]-Tbar)**2).sum())/v/(3*m*q),4)
    row['dispersion_T_over_3m_without']=round(float((T[rest]/(3*m)).var()/(T[rest]/(3*m)).mean()),4)
    print(json.dumps(row),flush=True)
