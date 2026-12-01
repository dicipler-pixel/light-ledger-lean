from exact import *
from fractions import Fraction as F
def sym5(s,t): return [F(s),F(t),1-2*F(s)-2*F(t),F(t),F(s)]
def sym6(s,t): return [F(s),F(t),F(1,2)-F(s)-F(t),F(1,2)-F(s)-F(t),F(t),F(s)]
# m=5 L=3 candidates near (0.1008,0.2829),(0.3226,0.1379),lam .8254
import itertools
best=None
cands=[]
for (s1,t1) in [(F(1,10),F(283,1000)),(F(1,10),F(7,25)),(F(21,200),F(57,200)),(F(1,9),F(2,7))]:
    for (s2,t2) in [(F(161,500),F(69,500)),(F(8,25),F(7,50)),(F(13,40),F(7,50)),(F(1,3),F(1,7))]:
        for lam in [F(4,5),F(5,6),F(33,40),F(17,20),F(41,50)]:
            r=Fval([sym5(s1,t1),sym5(s2,t2)],[lam,1-lam],5,3)
            if r['kkt_ok'] and r['covering_bad']==0:
                cands.append((r['ab'],(s1,t1,s2,t2,lam),r))
cands.sort(key=lambda z:z[0])
for c in cands[:6]:
    print("m5:",float(c[0]),c[1],"P=",float(c[2]['P']),"a=",float(c[2]['a']),"b=",float(c[2]['b']),"D=",float(c[2]['D']))
