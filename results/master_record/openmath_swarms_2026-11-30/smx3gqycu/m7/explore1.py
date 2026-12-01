import sys, itertools, time
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, '.')
from lib import nnls_res, floor_value, certify


def k4(s):
    return (s, 0.5 - s, 0.5 - s, s)


def k5(s, t):
    return (s, t, 1 - 2 * s - 2 * t, t, s)


def k6(s, t):
    u = 0.5 - s - t
    return (s, t, u, u, t, s)


print("=== guard rail: reflected lift m=4 L=2 p=(1/6,1/3,1/3,1/6) ===")
m, L = 4, 2
p = (Fr(1, 6), Fr(1, 3), Fr(1, 3), Fr(1, 6))
lam = (Fr(1),)
N = m * L
_, res = nnls_res(m, N, [[float(x) for x in p]], [1.0])
print("res=", res, " S-N=", -res / 4, " expect -2/9 =", -2 / 9)
print("S=", N - res / 4, " expect", 8 - 2 / 9)
P = float(sum(x * x for x in p))
print("P=", P, "a=", m * P, "b=", 1 + 2 * (-res / 4) / m, "ab=", m * P + 2 * P * (-res / 4))

print()
print("=== m=4, R=1: s grid, L=1,2,3 ===")
best = {}
for L in (1, 2, 3):
    bv = (9, None)
    for i in range(0, 501):
        s = i / 1000.0
        F, P, res = floor_value(4, L, [k4(s)], [1.0])
        if F < bv[0]:
            bv = (F, s)
    best[L] = bv
    print("L=", L, " min F=", bv)
