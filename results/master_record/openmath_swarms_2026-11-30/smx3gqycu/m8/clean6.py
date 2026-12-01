from fractions import Fraction as Fr
from certify import certify
best=None
for mu in (Fr(18,25),Fr(7,10),Fr(5,7)):
  for a in (Fr(23,200),Fr(1,9),Fr(29,250)):
    for u in (Fr(5,16),Fr(27,100),Fr(7,25)):
      p1=[a,a,u,u,a,a]
      if min(p1)<0 or 2*a+u!=Fr(1,2): continue
      for c in (Fr(1,5),Fr(41,200),Fr(21,100)):
        for v in (Fr(1,10),Fr(49,500),Fr(9,100)):
          p2=[c,c,v,v,c,c]
          if 2*c+v!=Fr(1,2): continue
          try:
            ab,P,R,S,y=certify([(mu,p1),(1-mu,p2)],6,3,verbose=False)
          except AssertionError:
            continue
          if best is None or ab<best[0]: best=(ab,mu,p1,p2,P,R,S)
print("best clean m=6:",best[0],float(best[0]))
print(" mu=",best[1]," p1=",[str(x) for x in best[2]]," p2=",[str(x) for x in best[3]])
print(" P=",best[4]," R_z=",best[5]," S=",best[6],float(best[6]))
