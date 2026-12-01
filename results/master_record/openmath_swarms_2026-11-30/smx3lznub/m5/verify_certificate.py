#!/usr/bin/env python3
"""Independent exact verification of the WT witness in certificate.json.

Uses only Python integers and fractions.  No floating point, numerical solver,
external package, or precomputed convolution/alpha/beta value is trusted.
"""
from fractions import Fraction as F
from math import isqrt
import json

with open("certificate.json", "r", encoding="utf-8") as f:
    z = json.load(f)
N = z["N"]
ups = F(z["upsilon"])
delta = F(z["delta"])
G = [[F(x) for x in row] for row in z["G"]]
H = [[F(x) for x in row] for row in z["H"]]
p = [F(x) for x in z["p"][0]]
K = len(p)
assert (N, ups, delta) == (200, F(10), F(1, 20))
assert K == len(G) == len(H) == 6
assert all(len(row) == N for row in G)
assert all(len(row) == 3*N for row in H)
assert all(x >= 0 for x in p) and sum(p) == 1
assert all(x >= 0 for row in G for x in row)
assert all(x >= 0 for row in H for x in row)
assert all(sum(row)*delta == 1 for row in G)
assert all(H[i][j] == 1 for i in range(K) for j in range(N, 2*N))

# E[w * t(j delta)] for the step-function witness.  Since this convolution
# is piecewise linear with knots at j delta, these 401 checks cover its
# whole required interval [0,2 upsilon].
conv = [
    sum(p[i]*G[i][m]*H[i][j+m]*delta
        for i in range(K) for m in range(N))
    for j in range(2*N+1)
]
assert min(conv) >= 1
jmin = min(range(2*N+1), key=lambda j: conv[j])

# Recompute both energies directly from the witness.
alpha = sum(p[i]*sum(x*x for x in H[i])*delta for i in range(K)) - 2*ups
beta = sum(p[i]*sum(x*x for x in G[i])*delta for i in range(K))
assert alpha > 0 and beta > 0
assert alpha == F(z["alpha"]) and beta == F(z["beta"])

P = 4*alpha*beta              # P = (2 sqrt(alpha beta))^2
gamma = F(94303, 50000)       # 1.88606 exactly
old = F(188607, 100000)       # 1.88607 exactly
assert P < gamma*gamma
assert gamma < old
# The lower bound c=sqrt(alpha beta)>=9/10 is used only to absorb the
# integer -1 in the general WT diameter inequality.
assert P > F(81, 25)          # 4 alpha beta > (9/5)^2

# Certify the theorem's k condition without evaluating a square root.
r = F(124763, 125000)
assert beta <= alpha*r*r      # sqrt(beta/alpha) <= r
k0_upper = 4*(1+ups*r)**2
assert k0_upper < 483

# A rigorous decimal enclosure, solely for display.
S = 10**18
q = isqrt(P.numerator*S*S//P.denominator)
blo, bhi = F(q, S), F(q+1, S)
assert blo*blo <= P < bhi*bhi

print("PASS: all witness constraints and 401 knot convolutions verified exactly")
print("atoms K =", K, "; grid N =", N, "; upsilon =", ups, "; delta =", delta)
print("alpha =", alpha)
print("beta =", beta)
print("minimum convolution knot j =", jmin, "; exact value =", conv[jmin])
print("2 sqrt(alpha beta) is in [%s, %s)" % (blo, bhi))
print("gamma^2 - 4 alpha beta =", gamma*gamma-P)
print("sqrt(beta/alpha) <=", r)
print("4(1+10r)^2 =", k0_upper, "< 483")
print("gamma =", gamma, "= 1.88606 < 1.88607")
print("Conclusion: d(k) >= k^2 - gamma*k^(3/2) for every integer k >= 483")
