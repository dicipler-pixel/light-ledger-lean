"""Polish a float optimum, round to rationals, certify exactly."""
import sys, json
import numpy as np
from fractions import Fraction as F
from scipy.optimize import minimize
from qp import build as fbuild, solve_S_ref
from search_mix import unpack, ab_at
from exact import certify


def kern_from_ab(m, a, b):
    c = 1.0 - a - b
    if m == 4:
        return [a / 2, (1 - a) / 2, (1 - a) / 2, a / 2]
    if m == 5:
        return [a / 2, b / 2, c, b / 2, a / 2]
    if m == 6:
        return [a / 2, b / 2, c / 2, c / 2, b / 2, a / 2]
    raise ValueError


def ab_float(m, L, abpairs, lam):
    N = L * m
    ks = [kern_from_ab(m, a, b) for (a, b) in abpairs]
    A, d = fbuild(m, ks, lam, L)
    S, z = solve_S_ref(A, d, nstart=2)
    P = sum(lam[r] * sum(v * v for v in ks[r]) for r in range(len(ks)))
    return P * (m + 2 * S - 2 * N), z, ks


def polish(m, L, a0, lam0):
    R = len(a0)
    x0 = np.array([v for pair in a0 for v in pair] + list(np.log(np.array(lam0) / lam0[-1])))
    # parametrise: a = sig(x1) * x2ish ; use direct (a, b) with penalty-free map
    def expand(x):
        pairs = []
        for r in range(R):
            a = x[2 * r]
            b = x[2 * r + 1]
            pairs.append((a, b))
        u = np.array([x[2 * R + r] for r in range(R)])
        e = np.exp(u - u.max())
        return pairs, list(e / e.sum())

    def f(x):
        pairs, lam = expand(x)
        if any(a < 0 or b < 0 or a + b > 1 for (a, b) in pairs):
            return 1e6 + 1e4 * sum(max(0, -a) + max(0, -b) + max(0, a + b - 1) for (a, b) in pairs)
        return ab_float(m, L, pairs, lam)[0]

    res = minimize(f, x0, method='Nelder-Mead',
                   options=dict(maxiter=20000, maxfev=20000, xatol=1e-12, fatol=1e-16))
    pairs, lam = expand(res.x)
    return pairs, lam, res.fun


def rationals(m, L, pairs, lam):
    best = None
    for D in (10, 20, 25, 50, 100, 200, 500, 1000, 2000):
        pr = [(F(round(a * D), D), F(round(b * D), D)) for (a, b) in pairs]
        lr = [F(round(l * D), D) for l in lam]
        # keep last weight as the remainder so that the sum is exactly 1
        s = sum(lr[:-1])
        if s >= 1 or any(l <= 0 for l in lr):
            continue
        lr[-1] = 1 - s
        if any(a < 0 or b < 0 or a + b > 1 for (a, b) in pr):
            continue
        ks = [[F(x) for x in kern_from_ab(m, float(a), float(b))] for (a, b) in pr]
        fl = [float(l) for l in lr]
        A, d = fbuild(m, [[float(x) for x in k] for k in ks], fl, L)
        S, z = solve_S_ref(A, d, nstart=2)
        P = sum(fl[r] * sum(float(x) ** 2 for x in ks[r]) for r in range(len(ks)))
        v = P * (m + 2 * S - 2 * len(ks) * 0 - 2 * L * m)
        if best is None or v < best[0]:
            best = (v, D, pr, lr, z)
    return best


if __name__ == '__main__':
    cases = [
        (4, 2, [(0.2, 0.0), (1.0, 0.0)], [0.2, 0.8]),
        (5, 3, [(0.328882, 0.448584), (0.101802, 0.300562)], [0.72578, 0.27422]),
        (6, 3, [(0.099722, 0.099722), (0.31222, 0.31222)], [0.26031, 0.73969]),
    ]
    out = {}
    for (m, L, a0, lam0) in cases:
        pairs, lam, fv = polish(m, L, a0, lam0)
        print(f"m={m} L={L} polished ab={fv:.12f} pairs={pairs} lam={lam}")
        b = rationals(m, L, pairs, lam)
        v, D, pr, lr, z = b
        print(f"   best rational D={D} pairs={[(str(a),str(bb)) for a,bb in pr]} lam={[str(l) for l in lr]} float-ab={v:.12f}")
        N = L * m
        ks = []
        for (a, bb) in pr:
            c = 1 - a - bb
            if m == 4:
                ks.append([a / 2, (1 - a) / 2, (1 - a) / 2, a / 2])
            elif m == 5:
                ks.append([a / 2, bb / 2, c, bb / 2, a / 2])
            else:
                ks.append([a / 2, bb / 2, c / 2, c / 2, bb / 2, a / 2])
        res = certify(m, ks, lr, L, z_float=z)
        if res is None:
            print("   CERTIFY FAILED")
            continue
        out[f"m{m}L{L}"] = dict(kernels=[[str(x) for x in k] for k in ks],
                                lam=[str(l) for l in lr],
                                S=str(res['S']), P=str(res['P']), a=str(res['a']),
                                b=str(res['b']), ab=str(res['ab']), abf=float(res['ab']),
                                w=[str(x) for x in res['w']], z=[str(x) for x in res['z']],
                                slack=[str(res['slack'][0]), res['slack'][1]])
    json.dump(out, open('certs.json', 'w'), indent=1)
    print("wrote certs.json")
