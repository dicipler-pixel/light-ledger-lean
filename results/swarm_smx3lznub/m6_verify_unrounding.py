"""Exact checks for unround_bound.md. Uses integers/Fractions only."""
from fractions import Fraction as F

alpha = F(944814, 1000000)
beta = F(941259, 1000000)
q = alpha * beta
published = F(188607, 100000)  # 1.88607
gamma = F(37721393, 20000000)  # 1.88606965

# Threshold: beta/alpha < (4991/5000)^2, via clearing denominators.
root_cmp = alpha * 4991**2 - beta * 5000**2
assert root_cmp > 0
threshold_upper = 4 * (1 + 10 * F(4991, 5000))**2
assert threshold_upper == F(30151081, 62500)
assert threshold_upper < 483

# Certificate conditions and remainder positivity.
assert 0 < q < 1
remainder_lower = q * (q + 481) - 1
assert remainder_lower > 0

# Gamma=2*sqrt(q) < gamma < published=1.88607.
gamma_square_margin = gamma**2 - 4*q
published_square_margin = published**2 - 4*q
assert gamma_square_margin > 0
assert gamma < published
assert published_square_margin > 0  # also proves Gamma < 1.88607 directly

print('q =', q)
print('root comparison numerator value =', root_cmp)
print('threshold upper bound =', threshold_upper)
print('R(k) lower bound =', remainder_lower)
print('gamma^2 - 4q =', gamma_square_margin)
print('1.88607^2 - 4q =', published_square_margin)
print('1.88607 - gamma =', published - gamma)
print('All exact rational checks passed.')
