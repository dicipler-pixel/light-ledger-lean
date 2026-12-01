import sys, json, time
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, '.')
from lib import nnls_res


def kernel(m, st):
    """symmetric kernel of length m from params st (unconstrained, folded into simplex)."""
    if m % 2 == 0:
        n = m // 2
        # params: (s, x) ; kernel = (s,t,..,t,s) with t = (1-2s)/(m-2) style -> use (s,t)
        pass
    raise SystemExit


def simp2(x, m):
    """map unconstrained 2 params to (s,t) with s,t>=0, s+t<=1/2."""
    s = abs(x[0]); t = abs(x[1])
    sc = s + t
    if sc > 0.5:
        s *= 0.5 / sc; t *= 0.5 / sc
    return s, t


def kern5(x):
    s, t = simp2(x, 5)
    return (s, t, 1 - 2 * s - 2 * t, t, s)


def kern6(x):
    s, t = simp2(x, 6)
    u = 0.5 - s - t
    return (s, t, u, u, t, s)


def kern4(x):
    s = abs(x[0]) % 0.5
    return (s, 0.5 - s, 0.5 - s, s)


def F_of(m, L, kernels, lams):
    N = L * m
    _, res = nnls_res(m, N, kernels, lams)
    P = sum(l * sum(x * x for x in p) for l, p in zip(lams, kernels))
    return P * (m - res / 2.0)


def lam_of(v):
    v = np.abs(np.asarray(v, float))
    if v.sum() <= 0:
        return np.ones(len(v)) / len(v)
    return v / v.sum()


def make_obj(m, L, R, kf):
    nk = 2  # params per kernel

    def obj(z):
        ks = [kf(z[2 * r:2 * r + 2]) for r in range(R)]
        if R == 1:
            lams = [1.0]
        else:
            lams = list(lam_of(z[2 * R:]))
        try:
            return F_of(m, L, ks, lams)
        except Exception:
            return 9.0
    return obj, 2 * R + max(R - 1, 0)


def search(m, L, R, kf, nstarts=25, seed=0):
    rng = np.random.default_rng(seed)
    obj, dim = make_obj(m, L, R, kf)
    best = (9.0, None)
    for it in range(nstarts):
        z0 = rng.normal(size=dim) * 0.4
        if it == 0:
            z0 = np.zeros(dim) + 1e-9
        r = minimize(obj, z0, method='Nelder-Mead',
                     options=dict(xatol=1e-10, fatol=1e-13, maxiter=6000, maxfev=6000))
        if r.fun < best[0]:
            best = (r.fun, r.x)
    return best


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'm4'
    if which == 'm4':
        for L in (1, 2, 3, 4, 6):
            b = search(4, L, 2, kern4, nstarts=20, seed=L)
            print("m=4 R=2 L=", L, "min F=", b[0], "z=", np.round(b[1], 6), flush=True)
    if which == 'm5':
        for R in (1, 2):
            for L in (1, 2, 3, 4):
                b = search(5, L, R, kern5, nstarts=30, seed=10 + L + R)
                print("m=5 R=", R, "L=", L, "min F=", b[0], "z=", np.round(b[1], 6), flush=True)
    if which == 'm6':
        for R in (1, 2, 3):
            for L in (1, 2, 3, 4):
                b = search(6, L, R, kern6, nstarts=40, seed=20 + L + R)
                print("m=6 R=", R, "L=", L, "min F=", b[0], "z=", np.round(b[1], 6), flush=True)
