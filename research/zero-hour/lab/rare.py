"""Resolve conditional rare direction changes by rank sampling. Does not add physical repeats."""

from order import *
from math import sqrt
import time

start = time.monotonic()
N = 1000000
b = 10000
xs = [(n, read(n)) for n in names if key(n)[-1] in [100, 2000]]
work = [
    (0, 4096, 20000),
    (825, 1645, 15000),
    (825, 2464, 15000),
    (825, 4096, 15000),
    (825, 2464, 20000),
    (0, 4096, 15000),
]
with open("rare.csv", "w") as f, open("rare-cells.csv", "w") as g:
    w = csv.writer(f)
    v = csv.writer(g)
    w.writerow(
        [
            "start",
            "stop",
            "k",
            "molecule",
            "N",
            "all_smaller",
            "fraction",
            "MCSE",
            "total_ties",
            "total_reversals",
        ]
    )
    v.writerow(
        [
            "start",
            "stop",
            "k",
            "molecule",
            "trial",
            "temp",
            "N",
            "shorter",
            "ties",
            "longer",
        ]
    )
    for i, (lo, hi, k) in enumerate(work):
        rng = np.random.default_rng([25214, i])
        acc = {
            m: np.zeros((3, 20 if m == "Toluene" else 15), dtype=int)
            for m in ["Toluene", "Anisole"]
        }
        good = Counter()
        for chunk in range(N // b):
            d = defaultdict(list)
            for n, y in xs:
                q = subset(y[lo:hi], k, rng, b)
                d[key(n)].append(q[:, 3] - q[:, 0])
            for m in acc:
                pairs = sorted((r, t) for a, r, t, p in d if a == m and p == 100)
                delta = np.array(
                    [
                        np.mean(d[m, r, t, 2000], 0) - np.mean(d[m, r, t, 100], 0)
                        for r, t in pairs
                    ]
                )
                good[m] += int((delta < 0).all(0).sum())
                acc[m] += np.array(
                    [(delta < 0).sum(1), (delta == 0).sum(1), (delta > 0).sum(1)]
                )
            if chunk % 20 == 19:
                print(
                    lo, hi, k, chunk + 1, round(time.monotonic() - start, 1), flush=True
                )
        for m in acc:
            p = good[m] / N
            assert np.all(acc[m].sum(0) == N)
            w.writerow(
                [
                    lo,
                    hi,
                    k,
                    m,
                    N,
                    good[m],
                    p,
                    sqrt(p * (1 - p) / N),
                    acc[m][1].sum(),
                    acc[m][2].sum(),
                ]
            )
            pairs = sorted((r, t) for a, r, t, j in d if a == m and j == 100)
            for j, (r, t) in enumerate(pairs):
                v.writerow([lo, hi, k, m, r, t, N, *acc[m][:, j]])
        f.flush()
        g.flush()
