# SCRIPT: IMPLICATION_CHECK
# (a) of the break: the step (*) => h(N) - sqrt(N) >= (1+t)/2 - o(1), checked numerically and with a deletion budget.
#   An empty cyclic window [a, a+L) of u*D leaves all k marks in the arc [a+L, a+v-1] of v - L positions; a set that is
#   Sidon mod v is Sidon in the integers for any representatives, so h(v - L) >= k, excess E = k - sqrt(v - L).
#   With m marks allowed in the window (deletion budget m): E_m = k - m - sqrt(v - L).
# Prints E for L = ceil(t v / k) at several q and t, against the limit (1+t)/2, and the Bonferroni root of
# 1 - t + t^2/2 - t^3/6 (rungs 1-3 only), and the alternating-series rung count needed for a positive lower bound.
import math
print("q      t    L        excess k - sqrt(v-L)   limit (1+t)/2   with budget m=2: E - 2")
for q in (101,1031,10007,1000003):
    v=q*q+q+1; k=q+1
    for t in (1,2,4,8):
        L=math.ceil(t*v/k); E=k-math.sqrt(v-L)
        print("%-7d %-4d %-8d %.4f                 %.2f            %.4f"%(q,t,L,E,(1+t)/2,E-2))
# Bonferroni with rungs 1..3 exact Poisson
f=lambda t:1-t+t*t/2-t**3/6
lo,hi=1.0,2.0
for _ in range(60):
    mid=(lo+hi)/2
    if f(mid)>0: lo=mid
    else: hi=mid
print("root of 1 - t + t^2/2 - t^3/6: t = %.4f ; excess (1+t)/2 = %.3f"%(lo,(1+lo)/2))
# smallest odd truncation index 2r-1 such that the truncated alternating Poisson series is > e^{-t}/2
for t in (2,4,8,16):
    for n in range(1,200,2):
        s=sum((-t)**j/math.factorial(j) for j in range(n+1))
        if s>0.5*math.exp(-t) and s<=math.exp(-t)*1.5: break
    print("t=%d: alternating series truncated at an odd index n = %d gives a lower bound >= e^-t/2 (n/t = %.2f; e = 2.72)"%(t,n,n/t))
