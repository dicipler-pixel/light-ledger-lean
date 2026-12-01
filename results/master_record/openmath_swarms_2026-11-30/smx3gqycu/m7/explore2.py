import sys
import numpy as np
sys.path.insert(0, '.')
from lib import nnls_res, floor_value


def k4(s):
    return (s, 0.5 - s, 0.5 - s, s)


def k5(s, t):
    return (s, t, 1 - 2 * s - 2 * t, t, s)


def k6(s, t):
    u = 0.5 - s - t
    return (s, t, u, u, t, s)


print("=== m=4 R=2 : grid over (s1,s2,lam), L=3 ===")
best = (9, None)
gs = [i / 40.0 for i in range(0, 21)]
gl = [i / 20.0 for i in range(1, 20)]
for s1 in gs:
    for s2 in gs:
        for l in gl:
            F, P, res = floor_value(4, 3, [k4(s1), k4(s2)], [l, 1 - l])
            if F < best[0]:
                best = (F, (s1, s2, l))
print("best F=", best)

# local refine with Nelder-Mead
from scipy.optimize import minimize


def obj(x, m, L, kf):
    s1, s2, l = x
    l = min(max(l, 1e-6), 1 - 1e-6)
    kk = kf(s1, s2)
    F, P, res = floor_value(m, L, [kk[0], kk[1]], [l, 1 - l])
    return F


if best[1]:
    r = minimize(obj, list(best[1]), args=(4, 3, lambda a, b: (k4(a), k4(b))),
                 method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-12, maxiter=4000))
    print("NM m=4 L=3:", r.x, r.fun)
    for L in (1, 2, 3, 5, 8):
        print("  L=", L, obj(r.x, 4, L, lambda a, b: (k4(a), k4(b))))
