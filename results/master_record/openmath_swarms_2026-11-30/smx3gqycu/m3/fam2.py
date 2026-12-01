from fractions import Fraction as Fr
import core
def box(m,l):
    assert (m-l)%2==0
    lo=(m-l)//2; p=[Fr(0)]*m
    for i in range(lo,lo+l): p[i]=Fr(1,l)
    return p
# n=2, m=4: lambda_1 ~ l^3 = 1, lambda_2 = 8 -> (1/9, 8/9)
m=4; kerns=[box(m,2),box(m,4)]
for lams in [[Fr(1,9),Fr(8,9)],[Fr(1,2),Fr(1,2)],[Fr(1,10),Fr(9,10)]]:
    ab,S,P=core.ab_exact(m,m,kerns,lams,verbose=True)
    print(lams,"P",P,"S",S,float(S) if S else None,"ab",ab,float(ab) if ab is not None else None,"target 0.9375")
# n=3, m=6: lambda_l ~ l^3 -> 1,8,27 (sum 36)
m=6;kerns=[box(m,2),box(m,4),box(m,6)]
s=1+8+27
lams=[Fr(1,s),Fr(8,s),Fr(27,s)]
ab,S,P=core.ab_exact(m,m,kerns,lams,verbose=True)
print(lams,"P",P,"S",S,float(S) if S else None,"ab",ab,float(ab) if ab is not None else None)
print("target n=3:",float(Fr(8,9)+Fr(2,9*9)-Fr(1,9*81)))
