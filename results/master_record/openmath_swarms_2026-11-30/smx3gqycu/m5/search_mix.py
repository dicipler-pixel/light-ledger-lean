"""Multistart search over mixtures: m, R, L set.  Numeric (float) only; candidates
are rationalised and certified separately."""
import sys, time, json
import numpy as np
from scipy.optimize import minimize
from qp import build, solve_S_ref


def unpack(m, R, x):
    """x -> (kernels, lam).  kernel coords from (z1,z2) in [0,1]^2 via
    (a,b,c) = (z1, (1-z1) z2, (1-z1)(1-z2));  lam = softmax(last R entries)."""
    ks = []
    for r in range(R):
        z1 = min(max(x[2 * r], 0.0), 1.0)
        z2 = min(max(x[2 * r + 1], 0.0), 1.0)
        a = z1
        b = (1 - z1) * z2
        c = (1 - z1) * (1 - z2)
        if m == 4:
            ks.append([a, 0.0, 0.0, 0.0] if False else [a / 2, (1 - a) / 2, (1 - a) / 2, a / 2])
        elif m == 5:
            ks.append([a / 2, b / 2, c, b / 2, a / 2])
        elif m == 6:
            ks.append([a / 2, b / 2, c / 2, c / 2, b / 2, a / 2])
        else:
            raise ValueError(m)
    u = np.array([x[2 * R + r] for r in range(R)])
    e = np.exp(u - u.max())
    lam = list(e / e.sum())
    return ks, lam


def ab_at(m, R, x, Lset):
    ks, lam = unpack(m, R, x)
    out = {}
    for L in Lset:
        N = L * m
        A, d = build(m, ks, lam, L)
        S, z = solve_S_ref(A, d, nstart=2)
        P = sum(lam[r] * sum(v * v for v in ks[r]) for r in range(R))
        out[L] = P * (m + 2.0 * S - 2 * N)
    return out


def run(m, R, Lset, nstarts, seed, target_L):
    rng = np.random.default_rng(seed)
    npar = 2 * R + R
    best = []
    for it in range(nstarts):
        x0 = np.concatenate([rng.random(2 * R), rng.normal(0, 1.0, R)])
        def f(x):
            return ab_at(m, R, x, [target_L])[target_L]
        res = minimize(f, x0, method='L-BFGS-B',
                       bounds=[(0.0, 1.0)] * (2 * R) + [(None, None)] * R,
                       options=dict(maxiter=300, eps=1e-7, ftol=1e-14))
        # Nelder-Mead polish
        res2 = minimize(f, res.x, method='Nelder-Mead',
                        options=dict(maxiter=2000, xatol=1e-10, fatol=1e-14))
        xb = res2.x if res2.fun < res.fun else res.x
        v = ab_at(m, R, xb, Lset)
        rec = (min(v.values()), list(map(float, xb)), v)
        best.append(rec)
    best.sort(key=lambda t: t[0])
    return best


if __name__ == '__main__':
    m = int(sys.argv[1]); R = int(sys.argv[2])
    Lset = [int(s) for s in sys.argv[3].split(',')]
    nstarts = int(sys.argv[4]); seed = int(sys.argv[5]); target_L = int(sys.argv[6])
    t0 = time.time()
    best = run(m, R, Lset, nstarts, seed, target_L)
    for v, x, vd in best[:8]:
        ks, lam = unpack(m, R, x)
        print(f"min={v:.10f} per-L={ {k: round(val,8) for k,val in vd.items()} } lam={[round(l,5) for l in lam]}")
        for p in ks:
            print("   p=", [round(t, 6) for t in p])
    print("time", time.time() - t0)
