import sys, itertools, time
import numpy as np
sys.path.insert(0, '.')
from fast import basis_forms, build_GH, lh_nnls, make_P


def evalF(G, h, N, Pm, terms):
    Gt, ht, P = build_GH(G, h, terms, Pm)
    mu, res = lh_nnls(Gt, ht, N)
    return P * (m_of(N, G) - res / 2.0), P, res, mu


def m_of(N, G):
    pass


def runner(m, L, G, h, Pm):
    N = L * m

    def F(terms):
        Gt, ht, P = build_GH(G, h, terms, Pm)
        mu, res = lh_nnls(Gt, ht, N)
        return P * (m - res / 2.0), P, res, mu
    return F


def simplex_grid(n):
    pts = []
    for i in range(n + 1):
        for j in range(n + 1 - i):
            pts.append((i / n, j / n))
    return pts


if __name__ == '__main__':
    m = int(sys.argv[1]); Lmax = int(sys.argv[2])
    grid = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    Pm = make_P(m)
    pts = simplex_grid(grid)
    print("m=", m, "grid pts=", len(pts))
    for L in range(1, Lmax + 1):
        N = L * m
        G, h = basis_forms(m, N)
        F = runner(m, L, G, h, Pm)
        # R=1
        best1 = (9, None)
        for (s, t) in pts:
            f = F([(1.0, s, t)])[0]
            if f < best1[0]:
                best1 = (f, (s, t))
        # R=2 over pairs of grid points, lam scan
        best2 = (9, None)
        for a in range(len(pts)):
            for b in range(a, len(pts)):
                for li in range(1, 20):
                    lam = li / 20.0
                    f = F([(lam, pts[a][0], pts[a][1]),
                           (1 - lam, pts[b][0], pts[b][1])])[0]
                    if f < best2[0]:
                        best2 = (f, (pts[a], pts[b], lam))
        print(f" L={L} R=1 best F={best1[0]:.9f} at s,t={best1[1]}", flush=True)
        print(f" L={L} R=2 best F={best2[0]:.9f} at {best2[1]}", flush=True)
        if m == 6:
            # R=3: box family and random triples
            boxes = [(0.0, 0.0), (0.0, 1.0 / 4), (1.0 / 6, 1.0 / 6)]
            if m == 6:
                best3 = (9, None)
                rng = np.random.default_rng(7)
                for trial in range(4000):
                    ks = [pts[rng.integers(len(pts))] for _ in range(3)]
                    l = rng.random(3); l /= l.sum()
                    f = F([(l[i], ks[i][0], ks[i][1]) for i in range(3)])[0]
                    if f < best3[0]:
                        best3 = (f, (ks, l))
                # box family with l^3 weights
                l3 = np.array([1.0, 8.0, 27.0]); l3 /= l3.sum()
                fb = F([(l3[i], boxes[i][0], boxes[i][1]) for i in range(3)])[0]
                print(f" L={L} R=3 boxfamily F={fb:.9f}   randbest={best3[0]:.9f} at {best3[1]}", flush=True)
