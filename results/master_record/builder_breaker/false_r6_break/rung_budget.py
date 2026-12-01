# SCRIPT: RUNG_BUDGET
# Target (4): the corrected rung budget "about 3.4 t". For the Poisson limit, Bonferroni truncated at an odd index n gives
# P(N=0) >= S_n = sum_{j<=n} (-1)^j t^j / j!. Readings per t: the least odd n with S_n >= e^{-t}/2 (the round-5 rebuild's
# target), the least odd n with S_n > 0 (any positive bound), n/t for each, and the large-t limit derived below:
# the tail after n is about t^{n+1}/(n+1)!, and it must be below e^{-t}/2, so (Stirling) n ln(n/(e t)) ~ t, i.e.
# n ~ alpha t with alpha ln(alpha/e) = 1, alpha = 3.5911 (derived). Also the exact-hypergeometric version at q = 2048
# (moments of the hypergeometric law in place of t^j), to see that the budget is a Poisson-limit statement.
# Writes mixer_eyes/rung_budget.csv on the clock t [mean gaps].
from decimal import Decimal as Dm, getcontext
import math
getcontext().prec=250
a=3.5
for _ in range(60): a=a-(a*math.log(a/math.e)-1)/math.log(a)      # Newton on a ln(a/e) = 1
print("large-t constant alpha (alpha ln(alpha/e) = 1) = %.4f"%a)
mpf=lambda x: Dm(x); exp=lambda x: x.exp()
def factorial(n): return Dm(math.factorial(n))
f=open('mixer_eyes/rung_budget.csv','w'); f.write("t [mean gaps],least odd n with S_n >= exp(-t)/2 [rungs],n/t [rungs per mean gap],least odd n with S_n > 0 [rungs],n/t for positivity [rungs per mean gap]\n")
for t in (1,2,3,4,6,8,12,16,24,32,48,64):
    t=mpf(t); half=exp(-t)/2; s=mpf(0); n_half=None; n_pos=None
    for n in range(0,800):
        s+=(-1)**n*t**n/factorial(n)
        if n%2==1:
            if n_pos is None and s>0: n_pos=n
            if n_half is None and s>=half: n_half=n; break
    print("t=%3d  n(e^-t/2) = %3d  n/t = %.3f   n(positive) = %3d  n/t = %.3f"%(int(t),n_half,n_half/float(t),n_pos,n_pos/float(t)))
    f.write("%d,%d,%.4f,%d,%.4f\n"%(int(t),n_half,n_half/float(t),n_pos,n_pos/float(t)))
f.close()
