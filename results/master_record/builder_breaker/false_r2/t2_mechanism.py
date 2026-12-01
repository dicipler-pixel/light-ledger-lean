# SCRIPT: T2_MECHANISM
# Parameter-free prediction of record quality along q = 2^m from the fixed-point compound-Poisson model (derived heuristic):
# best excess ~ 1.553 * ln M + 1/2, M = number of distinct images = phi(v)/(2 ord) ~ q^2/(6m) (Singer) — no fitted constant.
# Compared with the Rokicki-Dogon records (m = 11..21) and with the measured full-search values here (4096, 8192).
import math
RD={11:16.70,12:19.87,13:22.13,14:24.60,15:28.74,16:31.23,17:36.65,18:33.97,19:35.90,20:38.39,21:40.76}
print(" m   q        ln M    predicted  record   record-pred")
res=[]
for m,b in sorted(RD.items()):
    q=2.0**m; M=q*q/(6*m); pred=1.553*math.log(M)+0.5; res.append(b-pred)
    print("%2d  %8d  %6.2f   %6.2f    %6.2f   %+5.2f"%(m,q,math.log(M),pred,b,b-pred))
print("mean residual %+.2f, sd %.2f; growth of the prediction per doubling %.2f (= 2 ln 2 x 1.553 minus ln(1+1/m) x 1.553)"%(sum(res)/len(res),(sum((r-sum(res)/len(res))**2 for r in res)/(len(res)-1))**0.5,2*math.log(2)*1.553))
