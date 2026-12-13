import numpy as np, hashlib, pathlib, json, csv

f = pathlib.Path("search")
info = json.load(open(f / "18283453"))


def series(label, k):
    n = "PL_" + label + "_" + k + ".txt"
    p = f / ("18283453_" + n)
    assert "md5:" + hashlib.md5(p.read_bytes()).hexdigest() == next(
        a["checksum"] for a in info["files"] if a["key"] == n
    )
    x, y = np.loadtxt(p).T
    assert np.all(np.diff(x) > 0)
    return x, y


def width(x, y):
    q = x[np.searchsorted(y.cumsum() * 100, np.array([10, 25, 75, 90]) * y.sum())]
    return q[-1] - q[0], q[2] - q[1]


d = {}
for k in ("G", "G-MUA", "R", "R-MUA"):
    x, y = series("DC", k)
    assert np.all(y >= 0) and np.all(y == y.astype(int))
    j = y.argmax()
    r, s = series("Em", k)
    print(
        k,
        "N",
        y.sum(),
        "peak",
        x[j],
        "last",
        x[-1],
        "full widths",
        width(x, y),
        "spectral peak and range",
        r[s.argmax()],
        r[0],
        r[-1],
        "tail ratio",
        s[-1] / s.max(),
        flush=True,
    )
    d[k] = (x[j:] - x[j], y[j:].astype(int))
rng = np.random.default_rng(192)
with open("dot-scores.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "horizon",
            "condition",
            "counts",
            "W",
            "IQR",
            "equal_N",
            "thin_q025",
            "thin_median",
            "thin_q975",
        ]
    )
    for H in [5000, 2500, 7500]:
        if min(x[-1] for x, y in d.values()) < H:
            print("window unavailable", H)
            continue
        h = {k: (x[x <= H], y[x <= H]) for k, (x, y) in d.items()}
        n = min(20000, min(y.sum() for x, y in h.values()))
        for k, (x, y) in h.items():
            v = []
            for _ in range(100):
                a = rng.multivariate_hypergeometric(
                    y, n, size=100, method="marginals"
                ).cumsum(1)
                v.extend(x[(a * 10 >= 9 * n).argmax(1)] - x[(a * 10 >= n).argmax(1)])
            row = [H, k, y.sum(), *width(x, y), n, *np.quantile(v, [0.025, 0.5, 0.975])]
            w.writerow(row)
            print(*row, flush=True)
