from fractions import Fraction as Fr
from qp import *

p = [Fr(1,6),Fr(1,3),Fr(1,3),Fr(1,6)]
ab,P,R = ab_exact([(Fr(1),p)],4,1)
print("refl lift m=4 L=1:", "P=",P,"R=",R,"ab=",ab, float(ab))
for L in (2,3):
    ab2,P2,R2 = ab_exact([(Fr(1),p)],4,L)
    print("   L=",L,"R=",R2,"m-2R=",4-2*R2,"ab=",ab2,float(ab2))

print("--- m=4 scan, single kernel (s,1/2-s,1/2-s,s)")
for num in range(0,21):
    s=Fr(num,40)
    if s>Fr(1,2): break
    row=[]
    for L in (1,2,3):
        ab,P,R=ab_exact([(Fr(1),ker(s,None,4))],4,L)
        row.append((float(ab),float(R)))
    print(f"s={float(s):.3f}", ["ab=%.6f R=%.4f"%r for r in row])
