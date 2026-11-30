"""Independent exact verification of m8's m=32,L=4,R=16 certificate, from W_m32L4.npy only.
No use of the member's functions: recompute p, lam, the covering, a, b, gamma in Fractions."""
import numpy as np
from fractions import Fraction as F
from math import isqrt
W = np.load('.ultramath/smx34t3pt/m8/W_m32L4.npy', allow_pickle=True)
m, L, D = 32, 4, 10**9
n = L*m; N = m//2
assert W.shape == (N, n), W.shape
ells = list(range(1, N+1))
lam = [F(4*e**3, N**4) for e in ells[:-1]] + [F(2*N-1, N**2)]
assert sum(lam) == 1
print("lam sums to 1 exactly; R =", N, " n = Lm =", n)

def w(r, j):
    return F(1) if j >= n else F(int(W[r, j]), D)

# covering: sum_r lam_r * sum_{i in [N-e,N+e)} (1/(2e)) w^r_{q+i} >= 1,  0<=q<=n
worst = None; argw = None; eq = []
for q in range(n+1):
    tot = F(0)
    for r in range(N):
        e = ells[r]; lo, hi = N-e, N+e
        s = F(0)
        for i in range(lo, hi):
            s += F(1, 2*e) * w(r, q+i)
        tot += lam[r]*s
    if worst is None or tot < worst: worst, argw = tot, q
    if tot == 1: eq.append(q)
print("min covering value =", worst, "=", float(worst), " at q =", argw)
print("ALL >= 1 :", worst >= 1, "   #q with equality:", len(eq), eq[:5])

a = F(m)*sum(lam[r]*F(1, 2*ells[r]) for r in range(N))
Phi = sum(lam[r]*sum(F(int(x))**2 for x in W[r]) for r in range(N))/D**2
b = 1 + 2*(Phi/m - L)
g2 = a*b
print("a =", a, "=", float(a))
print("b =", b, "=", float(b))
print("b > 0 :", b > 0)
print("gamma^2 =", g2, "=", float(g2))
# upper enclosure of gamma
sc = 10**20
fl = g2.numerator*sc*sc//g2.denominator
lo = isqrt(fl)
if lo*lo*g2.denominator < g2.numerator*sc*sc: lo += 1
print("gamma <= ", lo/sc)
print("beats Hou-Zhao 0.9434925907 :", F(lo, sc) < F(9434925907, 10**10))
print("above 2sqrt2/3 :", g2 > F(8,9), "  gamma^2-8/9 =", float(g2-F(8,9)))
