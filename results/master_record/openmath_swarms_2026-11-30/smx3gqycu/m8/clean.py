from fractions import Fraction as Fr
from certify import certify
import itertools
# look for small-denominator m=5 witnesses with exact ab still < 0.8964
best=None
for lam1 in (Fr(9,10),Fr(29,32),Fr(7,8)):
  for s1 in (Fr(3,20),Fr(31,200),Fr(4,25)):
    for t1 in (Fr(11,50),Fr(43,200),Fr(9,40)):
      for s2 in (Fr(0),Fr(1,200)):
        for t2 in (Fr(3,25),Fr(59,500),Fr(1,8)):
          p1=[s1,t1,1-2*s1-2*t1,t1,s1]; p2=[s2,t2,1-2*s2-2*t2,t2,s2]
          if min(p1+p2)<0: continue
          try:
            ab,P,R,S,y=certify([(lam1,p1),(1-lam1,p2)],5,3,verbose=False)
          except AssertionError:
            continue
          if best is None or ab<best[0]: best=(ab,lam1,p1,p2,P,R,S)
print("best clean m=5:",best[0],float(best[0]))
print(" lam1=",best[1]," p1=",[str(x) for x in best[2]]," p2=",[str(x) for x in best[3]])
print(" P=",best[4]," R_z=",best[5]," S=",best[6],float(best[6]))
