# SCRIPT: BOUND_THRESHOLD
# Where does the round-4 explicit third-rung bound drop below 1 (and below 0.1), if Var(T) = 3 m q exactly?
# bound(q,t) = sqrt(sum'(T-Tbar')^2) * L^2 * sqrt(16 (ln L + 1) + 60.64 J) / (Tbar' * L(L-1)(L-2)),
# with sum'(T-Tbar')^2 ~ v * Var(T), Tbar' = (q^3-q)/(v-2), L = round(t v / k), J = floor(2 L^2 / v).
# Also the same with the constants measured in THEOREM_CONSTANTS (j = 0 part ~ 0.49 of 16, j != 0 ~ 0.13 of 60.64).
import math
def bound(q,t,c0=16,c1=60.64,m=1):
    v=q*q+q+1; k=q+1; L=round(t*v/k); J=(2*L*L)//v; Tb=(q**3-q)/(v-2)
    return math.sqrt(v*3*m*q)*L*L*math.sqrt(c0*(math.log(L)+1)+c1*J)/(Tb*L*(L-1)*(L-2))
for t in (1,2,4):
    for c0,c1,lab in ((16,60.64,'theorem constants'),(7.9,7.9,'measured constants')):
        q1=next(q for q in range(50,10**9,1) if bound(q,t,c0,c1)<1) if bound(10**8,t,c0,c1)<1 else None
        # geometric search for the 0.1 level
        q2=10
        while bound(q2,t,c0,c1)>=0.1: q2=int(q2*1.05)+1
        print("t=%d %-18s: bound < 1 from q ~ %s ; bound < 0.1 from q ~ %.2e ; bound at q=293: %.2f, q=2048: %.3f"%(t,lab,q1,q2,bound(293,t,c0,c1),bound(2048,t,c0,c1)))
