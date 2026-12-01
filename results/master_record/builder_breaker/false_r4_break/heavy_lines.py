# SCRIPT: HEAVY_LINES
# Identify the heaviest ratio lines at prime powers with v prime (q = 8, 27, 512, 1331) and test the law
# max_rho T(rho) ~ q^(4/3) (= q times the size of the subfield F_{q^(1/3)}). For each of the top lines print
# T, T/q^(4/3), and rho written as a signed sum of powers of p (search over digit sum <= 3), and count how many
# lines exceed 2*Tbar. Primes q (293, 677) as control.
import numpy as np, sys, itertools, json
sys.path.insert(0,'.')
from linearized_lines import Tcount
for q in [int(z) for z in sys.argv[1:]]:
    p,m,v,T=Tcount(q); Tbar=(q**3-q)/(v-2)
    reps={}
    for s in (1,2,3):
        for comb in itertools.combinations_with_replacement(range(3*m),s):
            for signs in itertools.product((1,-1),repeat=s):
                r=sum(sg*pow(p,i,v) for sg,i in zip(signs,comb))%v
                reps.setdefault(r,'+'.join(('' if sg>0 else '-')+'p^%d'%i for sg,i in zip(signs,comb)))
    top=np.argsort(T)[::-1][:12]
    heavy=int((T>2*Tbar).sum())
    print("q=%d p=%d m=%d Tbar=%.1f q^(4/3)=%.1f lines with T>2Tbar: %d"%(q,p,m,Tbar,q**(4/3),heavy))
    for r in top:
        print("   rho=%d T=%d T/Tbar=%.3f T/q^(4/3)=%.4f  rho as powers of p: %s ; 1/rho: %s ; 1-rho: %s"%(r,T[r],T[r]/Tbar,T[r]/q**(4/3),reps.get(int(r),'-'),reps.get(pow(int(r),-1,v),'-'),reps.get((1-int(r))%v,'-')))
