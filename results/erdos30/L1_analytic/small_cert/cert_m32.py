"""Exact rational certificate for the 16-box mixture at m=32, L=4.

Data: kernels ell=1..16 uniform boxes of width 2*ell centred at m/2=16,
weights lam_ell = 4*ell^3/16^4 (ell<16), lam_16 = 31/256; boundary vectors
w^(ell) in Q^128 with w_j = 1 for j >= 128, obtained by rounding the optimal
solution of the Hou-Zhao boundary QP to denominator D and applying the repair
of Hou-Zhao Lemma 3.2 (add eta to every entry).  Everything below is exact.

Prints: all covering inequalities (0<=q<=Lm), the minimum ratio, the last
inequality, a, b, gamma^2 and a decimal enclosure of gamma.
"""
import numpy as np
from fractions import Fraction
from math import isqrt
from scipy.optimize import nnls
from hzcore import build
from hzacc import box_family

m, L, D = 32, 4, 10 ** 9
n = L * m
N = m // 2
ells = list(range(1, N + 1))
ps = box_family(m, N)
lam = [Fraction(4 * e ** 3, N ** 4) for e in ells[:-1]] + [Fraction(2 * N - 1, N ** 2)]
assert sum(lam) == 1, sum(lam)

# --- numerical optimum of the boundary QP
B, c, d = build(m, L, ps, [float(x) for x in lam])
K = 0.5 * B.T / d[:, None]
y, rn = nnls(K, d, maxiter=200000)
w_num = (0.5 * (B.T @ y) / np.repeat(np.array([float(x) for x in lam]), n)).reshape(N, n)

# --- round to denominator D, then repair (Hou-Zhao Lemma 3.2)
W = np.round(w_num * D).astype(object)
lamf = lam


def cover_exact(Wmat):
    """min over 0<=q<=n of  sum_r lam_r sum_i p_i^(r) w_{q+i}^(r)   (w_j=1 for j>=n)"""
    out = []
    for q in range(n + 1):
        tot = Fraction(0)
        for r in range(N):
            e = ells[r]
            lo, hi = N - e, N + e
            s = Fraction(0)
            for i in range(lo, hi):
                j = q + i
                s += (Fraction(1, 2 * e)) * (Fraction(int(Wmat[r, j]), D) if j < n else Fraction(1))
            tot += lamf[r] * s
        out.append(tot)
    return out


cov = cover_exact(W)
mn = min(cov)
rho_q = []
for q in range(n):
    tot = Fraction(0)
    for r in range(N):
        e = ells[r]
        lo, hi = N - e, N + e
        for i in range(lo, min(hi, n - q)):
            tot += lamf[r] * Fraction(1, 2 * e)
    rho_q.append(tot)
eta = Fraction(0)
for q in range(n):
    if cov[q] < 1 and rho_q[q] > 0:
        eta = max(eta, (1 - cov[q]) / rho_q[q])
print("repair eta =", eta, "=", float(eta))
if eta > 0:
    add = -((- (eta * D).numerator) // (eta * D).denominator)   # ceil(eta*D)
    W = W + int(add)

cov = cover_exact(W)
mn = min(cov)
print(f"covering inequalities checked: {len(cov)}   min cover = {float(mn)}   min ratio = {float(mn)}")
print("ALL COVERING >= 1 :", all(x >= 1 for x in cov))
print("last inequality q=Lm is an equality :", cov[-1] == 1)

a = Fraction(m) * sum(lamf[r] * Fraction(1, 2 * ells[r]) for r in range(N))
Phi = Fraction(0)
for r in range(N):
    s = sum(Fraction(int(x)) ** 2 for x in W[r])
    Phi += lamf[r] * s
Phi = Phi / D ** 2
b = 1 + 2 * (Phi / m - L)
print(f"a = {a} = {float(a):.12f}   1/a sum check")
print(f"Phi = {Phi}  = {float(Phi):.9f}")
print(f"b = {b} = {float(b):.12f}")
g2 = a * b
print(f"gamma^2 = a*b = {g2} = {float(g2):.12f}")
scale = 10 ** 18
fl = g2.numerator * scale * scale // g2.denominator
lo = isqrt(fl)
if lo * lo * g2.denominator < g2.numerator * scale * scale:
    lo += 1
print(f"gamma = {lo/scale:.18f}  (upper enclosure at 1e-18)")
ref = {("Hou-Zhao 2026 certified", Fraction(9434925907, 10**10)),
       ("CHO 2025", Fraction(98183, 10**5)),
       ("2sqrt(2)/3 squared=8/9", None)}
print("gamma^2 - 8/9 =", float(g2 - Fraction(8, 9)))
np.save("W_m32L4.npy", np.array(W, dtype=object), allow_pickle=True)
print("boundary matrix saved: W_m32L4.npy  (integers over denominator", D, ")")
