from exact import *
from fractions import Fraction as F
def sym5(s,t): return [F(s),F(t),1-2*F(s)-2*F(t),F(t),F(s)]
def sym6(s,t): return [F(s),F(t),F(1,2)-F(s)-F(t),F(1,2)-F(s)-F(t),F(t),F(s)]
best=[]
for m,sym,L,cands in [
  (5,sym5,8, [((F(1,10),F(9,50)),(F(3,16),F(6,25))), ((F(1,10),F(9,50)),(F(11,60),F(6,25))),
              ((F(5,52),F(9,50)),(F(3,16),F(6,25))), ((F(1,10),F(9,50)),(F(15,80),F(6,25))),
              ((F(1,10),F(9,50)),(F(3,16),F(1,4))), ((F(1,10),F(18,100)),(F(3,16),F(24,100)))]),
  (6,sym6,8, [((F(1,10),F(1,10)),(F(9,50),F(9,50))), ((F(1,10),F(1,10)),(F(2,11),F(2,11))),
              ((F(1,9),F(1,9)),(F(9,50),F(9,50))), ((F(1,10),F(1,10)),(F(5,27),F(5,27))),
              ((F(3,32),F(3,32)),(F(9,50),F(9,50))),((F(1,10),F(1,10)),(F(19,105),F(19,105)))])]:
    for (a1,a2) in cands:
        for lam in [F(1,2),F(9,20),F(11,25),F(22,50),F(23,100),F(3,10)]:
            ks=[sym(*a1),sym(*a2)]; ws=[lam,1-lam]
            r=Fval(ks,ws,m,L)
            if r['kkt_ok'] and r['covering_bad']==0: best.append((m,L,r['ab'],a1,a2,lam,r))
best.sort(key=lambda z:z[2])
seen=set()
for b in best:
    key=(b[0],round(float(b[2]),7))
    if key in seen: continue
    seen.add(key)
    print(f"m={b[0]} L={b[1]}: ab={float(b[2]):.10f}  atoms={tuple(str(x) for x in b[3])},{tuple(str(x) for x in b[4])} lam={b[5]}  a={float(b[6]['a']):.6f} b={float(b[6]['b']):.6f}")
    if len(seen)>=5: break
