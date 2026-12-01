"""Quick multistart for larger R (dimension high, so cheap optimiser settings)."""
import sys, time
import numpy as np
from scipy.optimize import minimize
from search_mix import unpack, ab_at


def run(m, R, Lset, nstarts, seed, target_L, maxit=120):
    rng = np.random.default_rng(seed)
    best = []
    for it in range(nstarts):
        x0 = np.concatenate([rng.random(2 * R), rng.normal(0, 1.0, R)])

        def f(x):
            return ab_at(m, R, x, [target_L])[target_L]
        res = minimize(f, x0, method='L-BFGS-B',
                       bounds=[(0.0, 1.0)] * (2 * R) + [(None, None)] * R,
                       options=dict(maxiter=maxit, eps=1e-6, ftol=1e-12))
        res2 = minimize(f, res.x, method='Nelder-Mead',
                        options=dict(maxiter=400, xatol=1e-8, fatol=1e-12))
        xb = res2.x if res2.fun < res.fun else res.x
        v = ab_at(m, R, xb, Lset)
        best.append((min(v.values()), list(map(float, xb)), v))
    best.sort(key=lambda t: t[0])
    return best


if __name__ == '__main__':
    m = int(sys.argv[1]); R = int(sys.argv[2])
    Lset = [int(s) for s in sys.argv[3].split(',')]
    nstarts = int(sys.argv[4]); seed = int(sys.argv[5]); target_L = int(sys.argv[6])
    t0 = time.time()
    best = run(m, R, Lset, nstarts, seed, target_L)
    for v, x, vd in best[:5]:
        ks, lam = unpack(m, R, x)
        print(f"min={v:.10f} per-L={ {k: round(float(val),8) for k,val in vd.items()} } lam={[round(float(l),4) for l in lam]}")
        for p in ks:
            print("   p=", [round(float(t), 5) for t in p])
    print("time", time.time() - t0)
