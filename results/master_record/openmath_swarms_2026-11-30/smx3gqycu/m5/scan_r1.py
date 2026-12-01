"""R=1 scan: one kernel, all symmetric kernels of length m, L in 1..6."""
import sys, time, json
import numpy as np
from core import evaluate


def kernel_from_simplex(m, a, b, c):
    """a,b,c >= 0, a+b+c=1.  m=5: (a/2,b/2,c,b/2,a/2); m=6: (a/2,b/2,c/2,c/2,b/2,a/2).
    m=4: (a/2, b/2, b/2, a/2)  (c ignored)."""
    if m == 4:
        return [a / 2, (1 - a) / 2, (1 - a) / 2, a / 2]
    if m == 5:
        return [a / 2, b / 2, c, b / 2, a / 2]
    if m == 6:
        return [a / 2, b / 2, c / 2, c / 2, b / 2, a / 2]
    raise ValueError(m)


def scan(m, Ls, step):
    best = {}
    n = int(round(1.0 / step))
    for i in range(n + 1):
        for j in range(n + 1 - i):
            a, b = i * step, j * step
            c = 1.0 - a - b
            p = kernel_from_simplex(m, a, b, c)
            for L in Ls:
                r = evaluate(m, [p], [1.0], L)
                key = L
                if key not in best or r['ab'] < best[key][0]:
                    best[key] = (r['ab'], a, b, c, r['S'], r['P'])
    return best


if __name__ == '__main__':
    m = int(sys.argv[1])
    Ls = [int(x) for x in sys.argv[2].split(',')]
    step = float(sys.argv[3])
    t0 = time.time()
    best = scan(m, Ls, step)
    for L in sorted(best):
        ab, a, b, c, S, P = best[L]
        print(f"m={m} L={L} ab={ab:.10f} simplex=({a:.4f},{b:.4f},{c:.4f}) S={S:.8f} P={P:.8f}")
    print("time", time.time() - t0)
