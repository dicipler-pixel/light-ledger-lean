import numpy as np, csv

D = np.load("matrices.npz")


def quant(y, q):
    return np.searchsorted(np.cumsum(y), q * y.sum())


def mi(x):
    p = x / x.sum()
    expected = p.sum(1)[:, None] * p.sum(0)[None, :]
    good = p > 0
    return np.sum(p[good] * np.log2(p[good] / expected[good]))


def table(x, i, j):
    return np.array([[u[:, :j].sum(), u[:, j:].sum()] for u in (x[:i], x[i:])])


def gap(a):
    return a[1, 1] / a[1].sum() - a[0, 1] / a[0].sum()


dt = 12.5 / 4096
with open("joint.csv", "w") as f, open("joint-sensitivity.csv", "w") as g:
    w = csv.writer(f)
    v = csv.writer(g)
    w.writerow(
        [
            "condition",
            "sum_export",
            "non_integer",
            "median_col_0",
            "W_ns",
            "short_early",
            "short_late",
            "long_early",
            "long_late",
            "late_gap",
            "MI_bits_10x16",
            "TV_from_product_10x16",
        ]
    )
    v.writerow(
        ["condition", "threshold_nm", "q", "median_or_quantile_col_0", "late_gap"]
    )
    for k in ["none", "alpha", "beta", "both"]:
        x = D[k]
        assert x.min() >= 0
        y = x.sum(0)
        width = dt * (quant(y, 0.9) - quant(y, 0.1))
        j = quant(y, 0.5)
        a = table(x, 300, j + 1)
        p = x.reshape(10, 50, 16, 256).sum((1, 3)) / x.sum()
        null = p.sum(1)[:, None] * p.sum(0)[None, :]
        tv = abs(p - null).sum() / 2
        assert np.allclose(p.sum(1), null.sum(1)) and np.allclose(p.sum(0), null.sum(0))
        w.writerow(
            [k, x.sum(), (x % 1 != 0).sum(), j, width, *a.ravel(), gap(a), mi(p), tv]
        )
        print(
            k,
            "median",
            j,
            "width",
            width,
            "gap",
            gap(a),
            "MI",
            mi(p),
            "TV",
            tv,
            "null gap",
            gap(table(null, 6, 8)),
        )
        for q in [0.25, 0.5, 0.75]:
            c = quant(y, q)
            for nm in (630, 640, 650, 660, 670, 680):
                v.writerow([k, nm, q, c, gap(table(x, (nm - 500) * 2, c + 1))])
