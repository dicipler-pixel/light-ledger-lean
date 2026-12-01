import numpy as np, core, opt
from fractions import Fraction as Fr
import json
res={}
for (m,R,ns) in [(5,2,60),(6,2,40),(6,3,40)]:
    f,kerns,lams=opt.run(m,R,ns,seed=m*10+R)
    print("m",m,"R",R,"float ab",round(f,8))
    # rationalise
    kq=[]; lq=[]
    for k in kerns:
        kq.append([Fr(float(x)).limit_denominator(5000) for x in k])
    for x in lams:
        lq.append(Fr(float(x)).limit_denominator(5000))
    tot=sum(lq); lq=[x/tot for x in lq]
    for k in kq:
        assert sum(k)==1,(k,sum(k))
        assert all(k[i]==k[-1-i] for i in range(len(k)))
    ab,S,P=core.ab_exact(m,m,kq,lq,verbose=True)
    print("   rational:",[ [str(x) for x in k] for k in kq],[str(x) for x in lq])
    print("   exact ab",ab, float(ab) if ab is not None else None,"S",S,"P",P)
    res[(m,R)]=(str(ab),float(ab) if ab is not None else None,[[str(x) for x in k] for k in kq],[str(x) for x in lq])
print(json.dumps({str(k):v for k,v in res.items()},indent=1))
