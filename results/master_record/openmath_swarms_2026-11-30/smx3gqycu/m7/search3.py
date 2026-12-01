import sys, time
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, '.')
from fast import basis_forms, build_GH, lh_nnls, make_P


def clip_st(s, t):
    s = abs(s); t = abs(t)
    if s + t > 0.5:
        k = 0.5 / (s + t); s *= k; t *= k
    return s, t


def make_F(m, L):
    N = L * m
    G, h = basis_forms(m, N)
    Pm = make_P(m)

    def F(terms):
        Gt, ht, P = build_GH(G, h, terms, Pm)
        mu, res = lh_nnls(Gt, ht, N)
        return P * (m - res / 2.0)
    return F


def obj_factory(F, R):
    def obj(z):
        terms = []
        for r in range(R):
            s, t = clip_st(z[2 * r], z[2 * r + 1])
            terms.append([s, t])
        if R == 1:
            lams = [1.0]
        else:
            v = np.abs(np.array(z[2 * R:2 * R + R - 1], float))
            v = np.append(v, 1.0)
            lams = list(v / v.sum())
        terms = [(lams[r], terms[r][0], terms[r][1]) for r in range(R)]
        return F(terms)
    return obj


def opt(F, R, z0, seed=0):
    obj = obj_factory(F, R)
    r = minimize(obj, z0, method='Nelder-Mead',
                 options=dict(xatol=1e-12, fatol=1e-15, maxiter=8000, maxfev=8000))
    return r.fun, r.x


if __name__ == '__main__':
    m = int(sys.argv[1]); R = int(sys.argv[2])
    Ls = [int(x) for x in sys.argv[3].split(',')]
    t0 = time.time()
    for L in Ls:
        F = make_F(m, L)
        best = (9, None)
        starts = []
        rng = np.random.default_rng(1234)
        # structured starts: nested boxes
        if m % 2 == 0:
            n = m // 2
            for l in range(1, n + 1):
                # box of width 2l centred: kernel has s=0 at edges.. param in (s,t)
                w = 2 * l
                p = np.zeros(m); start = (m - w) // 2
                p[start:start + w] = 1.0 / w
                # map p to (s,t): p_0=s, p_1=t, mid=u
                starts.append((p[0], p[1]))
        else:
            for w in range(1, m + 1, 2):
                p = np.zeros(m); start = (m - w) // 2
                p[start:start + w] = 1.0 / w
                starts.append((p[0], p[1]))
        starts.append((1.0 / m, 1.0 / m))
        for trial in range(40):
            if trial < len(starts):
                z = []
                for r in range(R):
                    s, t = clip_st(starts[min(trial + r, len(starts) - 1)][0],
                                   starts[min(trial + r, len(starts) - 1)][1])
                    z += [s, t]
                z += [1.0 / R] * max(R - 1, 0)
            else:
                z = list(rng.normal(size=2 * R) * 0.2) + list(rng.random(max(R - 1, 0)))
            f, zz = opt(F, R, np.array(z, float))
            if f < best[0]:
                best = (f, zz.copy())
        print(f"m={m} R={R} L={L}  best F={best[0]:.12f}  z={np.round(best[1],8)}  t={time.time()-t0:.0f}s", flush=True)
