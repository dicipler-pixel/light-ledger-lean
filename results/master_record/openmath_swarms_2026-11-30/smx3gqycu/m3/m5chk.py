import numpy as np, core, opt
from fractions import Fraction as Fr
f,kerns,lams=opt.run(5,2,60,seed=52)
print("float ab",f)
for k in kerns: print("  k",[round(float(x),10) for x in k], "sym",np.allclose(k,k[::-1]),"sum",k.sum(),"min",k.min())
print("  lams",lams)
# rationalise: kernel (a,b,c,b,a) with c=1-2a-2b exactly
kq=[]
for k in kerns:
    a=Fr(float(k[0])).limit_denominator(10000); b=Fr(float(k[1])).limit_denominator(10000)
    c=1-2*a-2*b
    assert c>=0 and a+b<=Fr(1,2), (a,b,c)
    kq.append([a,b,c,b,a])
lq=[Fr(float(x)).limit_denominator(10000) for x in lams]
tot=sum(lq); lq=[x/tot for x in lq]
print("rational kerns",[[str(x) for x in k] for k in kq])
print("rational lams",[str(x) for x in lq])
ab,S,P=core.ab_exact(5,5,kq,lq,verbose=True)
print("EXACT ab",ab,float(ab) if ab is not None else None,"S",S,float(S) if S else None,"P",P)
print("8/9 =",float(Fr(8,9)),"  ab-(8/9) =",float(ab-Fr(8,9)) if ab is not None else None)
