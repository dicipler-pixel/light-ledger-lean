"""Global-ish coarse scan for R=2 at fixed m, L: all (a,b) simplex pairs on a grid
times all lambda on a grid.  Float only; used to locate basins."""
import sys, time
import numpy as np
from qp import build, solve_S_ref


def kern(m, a, b):
    c = 1.0 - a - b
    if m == 5:
        return [a / 2, b / 2, c, b / 2, a / 2]
    if m == 6:
        return [a / 2, b / 2, c / 2, c / 2, b / 2, a / 2]
    if m == 4:
        return [a / 2, (1 - a) / 2, (1 - a) / 2, a / 2]
    raise ValueError


def main():
    m = int(sys.argv[1]); L = int(sys.argv[2]); step = float(sys.argv[3]); lamstep = float(sys.argv[4])
    N = L * m
    n = int(round(1 / step))
    nl = int(round(1 / lamstep))
    pts = [(i * step, j * step, 1 - i * step - j * step)
           for i in range(n + 1) for j in range(n + 1 - i)]
    ks = [kern(m, a, b) for (a, b, c) in pts]
    Ps = [sum(v * v for v in p) for p in ks]
    t0 = time.time()
    best = (9.0, None)
    for i in range(len(pts)):
        for j in range(len(pts)):
            for li in range(1, nl):
                lam = li * lamstep
                A, d = build(m, [ks[i], ks[j]], [lam, 1 - lam], L)
                S, z = solve_S_ref(A, d, nstart=1)
                P = lam * Ps[i] + (1 - lam) * Ps[j]
                v = P * (m + 2 * S - 2 * N)
                if v < best[0]:
                    best = (v, (pts[i], pts[j], lam))
    print(f"m={m} L={L} step={step} best={best[0]:.10f} at {best[1]}")
    print("time", time.time() - t0)


main()
