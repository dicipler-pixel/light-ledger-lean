"""Independent exact check of m6's WT-triple certificate (cert_400.json).
All arithmetic in fractions.Fraction, no floats in any decision."""
import json, sys, math
from fractions import Fraction as F

d = json.load(open(sys.argv[1] if len(sys.argv)>1 else '.ultramath/smx34t3pt/m6/cert_400.json'))
ups = F(d['upsilon'][0], d['upsilon'][1])
sig = F(d['sigma'][0], d['sigma'][1])
N, K = d['N'], d['K']
Gd, Hd, Pd = d['G_den'], d['H_den'], d['p_den']
G = [[F(x, Gd) for x in row] for row in d['G']]
H = [[F(x, Hd) for x in row] for row in d['H']]
p = [F(x, Pd) for x in d['p']]
delta = ups / N
print(f"upsilon={ups} sigma={sig} N={N} K={K} delta={delta}")

# (ii) sum p = 1 and p >= 0
print("sum p =", sum(p), " all p>=0:", all(x>=0 for x in p))
# (ii) int w = 1  (w_i = sum_j G/den on cells of width delta, supported on [0,ups))
intw = delta*sum(sum(G[i]) for i in range(K))  # unweighted? no: E over atoms
print("check int w per atom:", [float(delta*sum(G[i])) for i in range(K)])
# (iii) E||t||^2 <= sigma+alpha ; (iv) E||w||^2 <= beta
Et = delta*sum(p[i]*sum(H[i][j]**2 for j in range(3*N)) for i in range(K))
Ew = delta*sum(p[i]*sum(G[i][j]**2 for j in range(N)) for i in range(K))
alpha = Et - sig
beta = Ew
print("E||t||^2 =", float(Et), " alpha = Et - sigma =", alpha, "=", float(alpha))
print("E||w||^2 =", float(Ew), " beta =", beta, "=", float(beta))

# (vi) covering: A_j = delta * sum_i p_i sum_{m<N} G[i][m] H[i][j+m] >= 1, j=0..2N
mins = None; argmin=None; mx=None
for j in range(2*N+1):
    s = F(0)
    for i in range(K):
        acc = F(0)
        Gi = G[i]; Hi = H[i]
        for m in range(N):
            if j+m < 3*N:
                acc += Gi[m]*Hi[j+m]
        s += p[i]*acc
    Aj = delta*s
    if mins is None or Aj < mins: mins, argmin = Aj, j
    if mx is None or Aj > mx: mx = Aj
print("min_j A_j =", mins, "=", float(mins), "at j =", argmin)
print("max_j A_j =", float(mx))
print("ALL COVERING HOLD (>=1):", mins >= 1)

# the comparison of interest:  b = 2*sqrt(alpha*beta) = sqrt(4*alpha*beta)
lhs = 4*alpha*beta
rhs = F(188607,100000)**2      # 1.88607^2
print()
print("4*alpha*beta =", lhs)
print("              =", float(lhs))
print("1.88607^2    =", rhs, "=", float(rhs))
print("4ab < 1.88607^2 (exact rational):", lhs < rhs, "  margin =", float(rhs-lhs))
# b itself, rigorously bracketed by integer square roots
num, den = lhs.numerator, lhs.denominator
lo = math.isqrt(num*den)              # sqrt(num/den) in [lo/den, (lo+1)/den)
hi = lo+1
print(f"b = sqrt(4ab) in [{lo}/{den}, {hi}/{den}] = [{lo/den:.12f}, {hi/den:.12f}]")
print("b < 1.88607 (rigorous):", F(hi,den) <= F(188607,100000))
# k0 = 4(1+ups*sqrt(beta/alpha))^2 <= 483, certified without floats:
#   need sqrt(beta/alpha) <= (sqrt(483)/2 - 1)/ups, and 21.977^2 = 482.9885 <= 483.
r = F(21977,1000)               # r = 21.977, and r^2 = 482.988529 <= 483, so r <= sqrt(483)
t = (r/2 - 1)/ups
print("k0 check: beta/alpha =", float(beta/alpha), " <= t^2 =", float(t*t),
      " ->", beta/alpha <= t*t)
print("  r = 21.977 with r^2 =", float(r*r), "<= 483, so r <= sqrt(483); t = (r/2-1)/ups =", float(t))
print("  hence k0 = 4(1+ups*sqrt(beta/alpha))^2 <= 4(1+ups*t)^2 < 483 rigorously.")
