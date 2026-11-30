"""Independent exact replay of the supplied kernel-boundary certificate
against Hou-Zhao (arXiv:2607.01169v3) Theorem 2.1.

Written from the paper's formulas (2),(3),(4); arithmetic is integer /
Fraction only; the only rounding is the final rational enclosure of sqrt.

Structure of the certificate (format sidon-centered-uniform-v1):
  R = n kernels, indexed l = 1..n.
  lambda_l = 4 l^3 / n^4  (l < n),  lambda_n = (2n-1)/n^2.
  p^(l) = uniform on [n-l, n+l) of mass 1, i.e. p_i = 1/(2l) on that arc.
  w^(l)_j = (floor(pulse_j^(l)/l) + repair)/D   for j < Lm,  w = 1 for j >= Lm,
  where pulse^(l) is the step function whose increments are the renewal
  numerators v at the positions 2k + (n-l) and 2k + (n+l).
This file checks: weight positivity/sum, all Lm+1 covering inequalities,
the last one being an equality, and recomputes a, b, gamma from (3),(4).
"""
import json, sys
from fractions import Fraction
from math import isqrt

path = sys.argv[1] if len(sys.argv) > 1 else "varlamov_certificate.json"
c = json.load(open(path))
n, m, L, D, repair = c["n"], c["m"], c["L"], c["D"], c["repair"]
v = c["renewal_numerators"]
size = L * m                     # number of head indices j < Lm
assert m == 2 * n and len(v) == (size + 1) // 2

fails = []
def chk(ok, msg):
    print(("PASS  " if ok else "FAIL  ") + msg)
    if not ok:
        fails.append(msg)

# ---- mixing weights, exact -------------------------------------------------
lam = [Fraction(4 * l ** 3, n ** 4) for l in range(1, n)]
lam.append(Fraction(2 * n - 1, n * n))
chk(all(x > 0 for x in lam), "weights lambda_r > 0 for every r")
chk(sum(lam) == 1, f"sum_r lambda_r = {sum(lam)} = 1")
chk(len(lam) == n, f"number of components R = {n}")

# ---- boundary vectors, exact integer numerators over the common denom D ----
# wnum[l][j] = floor(pulse/l) + repair, so that w = wnum / D.
wnum = []
for l in range(1, n + 1):
    left, right = n - l, n + l
    diff = [0] * (size + 1)          # increments of pulse
    for k, val in enumerate(v):
        a0, a1 = 2 * k + left, 2 * k + right
        if a0 < size:
            diff[a0] += val
            if a1 < size:
                diff[a1] -= val
    row, run = [], 0
    for j in range(size):
        run += diff[j]
        row.append(run // l + repair)   # floor for run >= 0 (all pulses >= 0)
    wnum.append(row)
chk(all(all(x >= 0 for x in row) for row in wnum), "all w_j >= 0 on the head")

# ---- covering inequalities, exact integer form -----------------------------
# cover[q] = sum_l coeff_l * ( sum_{i=n-l}^{n+l-1} wnum[l][q+i] ),  coeff_l = lam_l/(2l)*(2n^4)
common = 2 * n ** 4
coeff = []
for l in range(1, n + 1):
    x = lam[l - 1] / Fraction(2 * l) * common
    assert x.denominator == 1
    coeff.append(x.numerator)

cover = [0] * (size + 1)
for l in range(1, n + 1):
    row = wnum[l - 1]
    # padded with D on the tail (w_j = 1 for j >= Lm) so that q up to Lm works
    pref = [0] * (size + 1 + m)
    for j in range(size + m):
        pref[j + 1] = pref[j] + (row[j] if j < size else D)
    left, right = n - l, n + l
    cf = coeff[l - 1]
    for q in range(size + 1):
        cover[q] += cf * (pref[q + right] - pref[q + left])

target = common * D
mn = min(cover)
argmin = cover.index(mn)
chk(len(cover) == size + 1 == 12289, f"count of covering inequalities = {len(cover)}")
chk(mn >= target, f"every covering inequality holds; min over q of cover/target = {Fraction(mn, target)}")
chk(cover[size] == target, f"last inequality q = Lm is an equality (cover = {cover[size]} = target)")
print(f"      slacks: min cover = {mn}, target = {target}, "
      f"min ratio = {float(Fraction(mn, target)):.17f}, argmin q = {argmin}")
print(f"      number of tight inequalities: {sum(1 for x in cover if x == target)}")

# ---- a and b from (3),(4) ---------------------------------------------------
# sum_i (p_i^(l))^2 = 1/(2l);  ||w^(l)||^2 = sum_j wnum^2 / D^2
a = m * sum(lam[l - 1] / (2 * l) for l in range(1, n + 1))
sq = [sum(x * x for x in row) for row in wnum]
bsum = sum(lam[l - 1] * Fraction(sq[l - 1], D * D) for l in range(1, n + 1))
b = 1 + 2 * (bsum / m - L)
print(f"      a = {a}  = {float(a):.17f}")
print(f"      b = {b}  = {float(b):.17f}")
chk(a > 0 and b > 0, "a > 0 and b > 0")
g2 = a * b
print(f"      a*b = {g2} = {float(g2):.20f}")

# rigorous enclosure of gamma = sqrt(ab) by rationals
P = 10 ** 30
scaled = g2.numerator * P * P // g2.denominator     # floor(ab * P^2)
g_lo_num = isqrt(scaled)
if g_lo_num * g_lo_num * g2.denominator < g2.numerator * P * P:
    pass  # g_lo_num is floor, so g_lo_num/P <= gamma
g_hi_num = isqrt(scaled) + 1
print(f"      gamma in [{g_lo_num/P:.18f}, {g_hi_num/P:.18f}]  (width 1e-30)")
print(f"      gamma^2 - 8/9 = {float(g2 - Fraction(8, 9)):.3e}")
print(f"      gamma - 2sqrt2/3 = {float(g2 - Fraction(8,9))/ (2*float(Fraction(8,9))**0.5):.3e}")
print()
print("FAILURES:", len(fails))
sys.exit(1 if fails else 0)
