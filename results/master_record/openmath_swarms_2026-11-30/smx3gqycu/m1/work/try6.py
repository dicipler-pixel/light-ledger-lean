from exact import *
from fractions import Fraction as F
def sym6(s,t): return [F(s),F(t),F(1,2)-F(s)-F(t),F(1,2)-F(s)-F(t),F(t),F(s)]
cands=[]
# diagonal 2-atom: (a,a),(b,b) lam
for a in [F(1,15),F(2,31),F(7,100),F(1,14),F(3,40),F(1,16)]:
    for b in [F(4,25),F(1,6),F(8,49),F(17,100),F(1,7),F(9,50)]:
        for lam in [F(23,100),F(1,5),F(1,4),F(3,10),F(19,100),F(9,40)]:
            r=Fval([sym6(a,a),sym6(b,b)],[lam,1-lam],6,3)
            if r['kkt_ok'] and r['covering_bad']==0: cands.append((r['ab'],(a,b,lam),r))
cands.sort(key=lambda z:z[0])
for c in cands[:5]:
    print("m6 L=3:",float(c[0]),c[1],"a=",float(c[2]['a']),"b=",float(c[2]['b']),"D=",float(c[2]['D']))
print()
# also m=6 with relaxed-body optimal moments (s,t)~(0.13873,0.13873) cov rank1
# general 2-atom (s1,t1),(s2,t2),lam - try around (0.0994,0.0994),(0.178,0.178) equal weights
cands=[]
for a in [F(1,10),F(1,11),F(9,100)]:
    for b in [F(9,50),F(4,22),F(17,100),F(2,11)]:
        for lam in [F(1,2),F(11,25),F(9,20)]:
            r=Fval([sym6(a,a),sym6(b,b)],[lam,1-lam],6,8)
            if r['kkt_ok'] and r['covering_bad']==0: cands.append((r['ab'],(a,b,lam),r))
cands.sort(key=lambda z:z[0])
for c in cands[:5]:
    print("m6 L=8:",float(c[0]),c[1],"a=",float(c[2]['a']),"b=",float(c[2]['b']),"D=",float(c[2]['D']))
