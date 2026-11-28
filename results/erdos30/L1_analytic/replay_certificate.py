"""Independent replay of the November certificate against Hou-Zhao Theorem 2.1.

Implemented from the paper's own formulas, not from the supplier's verifier:
  (2)  sum_r ( lam_r * sum_{i=0}^{m-1} p_i^(r) w_{q+i}^(r) ) >= 1   for 0 <= q <= Lm
  (3)  a = m * sum_r lam_r * sum_i (p_i^(r))^2
  (4)  b = 1 + 2*( (1/m) * sum_r lam_r * sum_{j=0}^{Lm-1} (w_j^(r))^2 - L )
  then  F(N) <= N^{1/2} + sqrt(a*b) N^{1/4} + O(1).
Kernels: the certificate's format fixes p^(r) as the centred uniform box of width 2l.
Boundaries: w_j = ( floor(pulse_j / l) + repair ) / D, tail w_j = 1 for j >= Lm.
All arithmetic integer except the final sqrt enclosure.
"""
import json, sys
from fractions import Fraction
from math import isqrt

c = json.load(open(sys.argv[1] if len(sys.argv) > 1 else
    ".ultramath/smx0jzzbu/m1/verification/varlamov_certificate.json"))
n, m, L, D, repair = c["n"], c["m"], c["L"], c["D"], c["repair"]
v = c["renewal_numerators"]
size = L * m
FAIL = []
def check(ok, msg):
    print(("PASS  " if ok else "FAIL  ") + msg)
    if not ok: FAIL.append(msg)

check(m == 2*n, f"m = 2n ({m} = 2*{n})")
check(len(v) == (size+1)//2, f"renewal numerators: {len(v)} entries for size {size}")

common = 2*n**4
cover = [0]*(size+1)
weight_sum = Fraction(0)
kernel_energy = Fraction(0)
energy_num = 0
for ell in range(1, n+1):
    lam = Fraction(4*ell**3, n**4) if ell < n else Fraction(2*n-1, n*n)
    weight_sum += lam
    left, right = n-ell, n+ell
    # p^(ell): 1/(2ell) on [n-ell, n+ell); sum of p^2 = 1/(2ell)
    kernel_energy += m*lam/Fraction(2*ell)
    coeff = lam/Fraction(2*ell)*common
    assert coeff.denominator == 1
    coeff = coeff.numerator
    changes = [0]*(size+1)
    for k, val in enumerate(v):
        first, end = 2*k+left, 2*k+right
        if first < size:
            changes[first] += val
            changes[min(end, size)] -= val
    total = 0
    squares = 0
    padded = []
    for j in range(size):
        total += changes[j]
        wj = total//ell + repair
        padded.append(wj)
        squares += wj*wj
    energy_num += (lam.numerator * (n**4 // lam.denominator) if False else 0)
    wn = lam*n**4
    assert wn.denominator == 1
    energy_num += wn.numerator * squares
    padded += [D]*m
    running = sum(padded[left:right])
    for q in range(size+1):
        cover[q] += coeff*running
        if q < size:
            running += padded[q+right] - padded[q+left]

check(weight_sum == 1, f"mixing weights are non-negative and sum to 1 (sum = {weight_sum})")
target = common*D
mn = min(cover)
check(mn >= target, f"all {size+1} covering inequalities hold (min cover / target = {Fraction(mn, target)})")
check(cover[-1] == target, f"the last inequality q = Lm holds with equality ({cover[-1] == target})")
a = kernel_energy
b = 1 + 2*(Fraction(energy_num, n**4 * D * D * m) - L)
check(a > 0 and b > 0, f"a = {a} > 0 and b = {Fraction(b).limit_denominator(10**6)}... > 0")
g2 = a*b
# rigorous decimal enclosure of sqrt(g2)
scale = 10**18
fl = g2.numerator*scale*scale//g2.denominator
lo = isqrt(fl)
if lo*lo*g2.denominator < g2.numerator*scale*scale: lo += 1   # ceiling
print(f"      gamma = sqrt(ab) = {lo/scale:.18f}  (ceiling at 1e-18)")
print(f"      gamma^2 = {float(g2):.18f}")
for name, ref in (("0.9428095 (the claim)", Fraction(9428095,10**7)),
                  ("0.9434925907 (Hou-Zhao certified)", Fraction(9434925907,10**10)),
                  ("0.98183 (CHO)", Fraction(98183,10**5))):
    print(f"      vs {name}: gamma {'<' if g2 < ref*ref else '>='} ref  ({float(ref*ref - g2):+.3e} in squares)")
print()
print("FAILURES:", len(FAIL))
