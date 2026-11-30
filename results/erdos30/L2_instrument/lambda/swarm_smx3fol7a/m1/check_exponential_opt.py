#!/usr/bin/env python3
"""Exact-arithmetic checks for quantitative_limit.md.

No floating point is used for any sign decision. Decimal inputs are Fractions;
sin/cos are enclosed by Taylor polynomials and factorial remainders.
"""
from fractions import Fraction as F
from math import factorial


def iv_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def iv_neg(a):
    return -a[1], -a[0]


def iv_mul(a, b):
    z = [a[i] * b[j] for i in (0, 1) for j in (0, 1)]
    return min(z), max(z)


def iv_const(x):
    x = F(x)
    return x, x


def trig_interval(x, degree=61):
    """Rigorously enclose sin(x), cos(x), x >= 0, using exact Fractions."""
    x = F(x)
    sine = F(0)
    cosine = F(0)
    k = 0
    while 2*k+1 <= degree:
        term = x**(2*k+1) / factorial(2*k+1)
        sine += term if k % 2 == 0 else -term
        k += 1
    k = 0
    while 2*k <= degree:
        term = x**(2*k) / factorial(2*k)
        cosine += term if k % 2 == 0 else -term
        k += 1
    # Taylor's theorem, with every derivative bounded by one.
    rem = x**(degree+1) / factorial(degree+1)
    return (sine-rem, sine+rem), (cosine-rem, cosine+rem)


def A_interval(x):
    """x*cos(x)-sin(x), the numerator of x^2 d(sin x/x)/dx."""
    s, c = trig_interval(x)
    return iv_add(iv_mul(iv_const(x), c), iv_neg(s))


def p(x):
    return F(x).numerator / F(x).denominator


# A'(x)=-x sin(x)>0 on (pi,2pi), so this sign bracket isolates its
# unique root there. It brackets x*=4.493409457909064175... .
a = F('4.493409457909063')
b = F('4.493409457909066')
Aa, Ab = A_interval(a), A_interval(b)
assert Aa[1] < 0, [p(z) for z in Aa]
assert Ab[0] > 0, [p(z) for z in Ab]
print('root derivative signs: PASS')
print('x* in', a, b)

# At the root sin(x*)/x*=cos(x*)<0. Cos increases on (pi,3pi/2).
_, ca = trig_interval(a)
_, cb = trig_interval(b)
c_min = ca[0], cb[1]
assert c_min[0] < c_min[1] < F(-1, 5)  # enough for every h >= 5
assert 1 + 4*c_min[0] > 0              # h <= 4 cannot contradict positivity
print('c_min bracket:', *(p(z) for z in c_min))
print('c_min < -1/5 and 1+4*c_min > 0: PASS')

for h in (5, 8, 12):
    qlo = (h+1)*(1+h*c_min[0])
    qhi = (h+1)*(1+h*c_min[1])
    assert qhi < 0
    print(f'h={h}: (h+1)(1+h*c_min) in [{p(qlo)}, {p(qhi)}], negative: PASS')

# Independently certify the simple rational frequency lambda=9. Here
# c=sin(9/2)/(9/2); this avoids all reference to the optimized root.
s9, _ = trig_interval(F(9, 2))
c9 = tuple(z/F(9, 2) for z in s9)
for h in (5, 8, 12):
    qhi = (h+1)*(1+h*c9[1])
    assert qhi < 0
    print(f'h={h}, lambda=9: exact rational Taylor upper bound {p(qhi)} < 0')

# The tiling identity for the upper construction. On x=m+t, 0<t<1,
# only the hats centred at m and m+1 contribute and (1-t)+t=1.
def g(t):
    t = F(t)
    return max(F(0), 1-abs(t))
for m in range(-3, 4):
    for t in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
        x = m+t
        total = sum(g(x-r) for r in range(-8, 9))
        assert total == 1, (x, total)
print('triangular translates tile with sum exactly 1: PASS')

# Exact mass and first absolute moment, by polynomial antiderivatives.
mass_left = F(1, 2)             # int_0^1 (1-t) dt = [t-t^2/2]_0^1
first_abs = F(1, 2) - F(1, 3)  # int_0^1 t(1-t) dt
assert 2*mass_left == 1 and 2*first_abs == F(1, 3)
print('triangular mass=1 and mean=0 by symmetry: PASS')

print('ALL EXACT CHECKS PASSED')
