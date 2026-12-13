"""Read original Beuting ZIP directly. Sensitivity analysis, no fit or deconvolution."""

import io, hashlib, pathlib, re, sys, zipfile
import numpy as np, pandas as pd

p = pathlib.Path(sys.argv[1])
assert hashlib.md5(p.read_bytes()).hexdigest() == "d32fb8b08d2585c7d05c7b4d994457d3"
z = zipfile.ZipFile(p)


def read(name):
    x, y = np.loadtxt(io.BytesIO(z.read(name)), delimiter=",").T
    assert (
        len(x) == 4096
        and np.all(x == np.arange(4096) * 125 / 1024)
        and np.all(y == y.astype(int))
        and min(y) >= 0
    )
    return y.astype(int)


peak = int(read(next(n for n in z.namelist() if n.endswith("IRF.txt"))).argmax())
assert peak == 825


def W(x):
    y = np.cumsum(x)
    lo, hi = np.searchsorted(10 * y, [y[-1], 9 * y[-1]])
    return (hi - lo) * 125 / 1024


out = []
total = np.zeros(4096, dtype=int)
for n in sorted(z.namelist()):
    if not n.endswith(".spc.txt"):
        continue
    m, i, j, t, p = re.search(
        r"(Toluene|Anisole)/Trial (\d+)/time traces/(\d+)_T=(-?\d+)C_p=(\d+)mbar", n
    ).groups()
    y = read(n)
    total += y
    d = dict(
        m=m,
        i=int(i),
        T=int(t),
        P=int(p),
        id=int(j),
        N=y.sum(),
        raw=W(y),
        floor=y[:600].mean(),
    )
    for nb in [200, 400, 600, 750]:
        # Constant offset control, signed cumulative first passage with no clipping.
        a = nb * y[peak:] - sum(y[:nb])
        c = a.cumsum()
        assert c[-1] > 0
        lo, hi = [np.flatnonzero(10 * c >= q * c[-1])[0] for q in (1, 9)]
        d[f"F{nb}"] = (hi - lo) * 125 / 1024
    for left, right in [(300, 500), (500, 700), (300, 700)]:
        for stop in [3700, 3800, 3887]:
            d[f"U{stop}"] = W(y[peak:stop])
            a = (right - left) * y[peak:stop] - sum(y[left:right])
            c = a.cumsum()
            assert c[-1] > 0
            lo, hi = [np.flatnonzero(10 * c >= q * c[-1])[0] for q in (1, 9)]
            d[f"G{left}_{right}_{stop}"] = (hi - lo) * 125 / 1024
            if (left, right, stop) == (300, 700, 3800):
                d["clip"] = W(np.maximum(a, 0))

                def quant(q, k):
                    return k + (q * c[-1] / 10 - c[k - 1]) / a[k]

                d["linear"] = (quant(9, hi) - quant(1, lo)) * 125 / 1024
    for lag in [0, 16, 40, 80, 160, 320]:
        a = peak + lag
        d[f"W{lag}"] = W(y[a:])
        for width in [128, 256, 512, 800]:
            b = y[a : a + 3 * width].reshape(3, width).sum(1)
            u, v = -np.diff(b)
            assert u > 0
            d[f"D{lag}_{width}"] = v / u
        # common windows anchored at same time for each molecule
        d[f"L{lag}"] = y[a + 256 : a + 512].sum() / y[a : a + 256].sum()
    out.append(d)
assert (
    total[:200].sum() == total[3887:].sum() == 0 and total[200] > 0 and total[3886] > 0
)
print(
    "pooled zero bins",
    np.flatnonzero(total == 0).size,
    "first last nonzero bins",
    np.flatnonzero(total)[[0, -1]],
)
np.savetxt("totals.csv", total, fmt="%d", header="pooled counts in original bin order")
df = pd.DataFrame(out)
df.to_csv("cells.csv", index=False)
assert len(df) == 293
g = df.groupby(["m", "i", "T", "P"]).mean(numeric_only=True)
assert len(g) == 280
ans = []
for m in ["Toluene", "Anisole"]:
    h = g.loc[m]
    for f in ["raw"] + list(d)[8:]:
        w = h[f].unstack("P")
        for lo, hi in [(100, 2000), (100, 400), (100, 600), (800, 2000)]:
            for label, mask in [
                ("all", np.ones(len(w), bool)),
                ("cold", w.index.get_level_values("T") <= 1),
                ("cool", w.index.get_level_values("T") == 10),
                ("warm", w.index.get_level_values("T") == 19),
            ]:
                b = w.loc[mask, hi] - w.loc[mask, lo]
                ans.append(
                    [
                        m,
                        f,
                        lo,
                        hi,
                        label,
                        len(b),
                        sum(b < 0),
                        sum(b > 0),
                        sum(b == 0),
                        np.median(b),
                    ]
                )
r = pd.DataFrame(
    ans,
    columns=[
        "m",
        "f",
        "start",
        "stop",
        "temperature",
        "N",
        "down",
        "up",
        "tie",
        "median",
    ],
)
r.to_csv("summary.csv", index=False)
print(
    r[
        (r.f.isin(["raw", "W80", "D80_256", "L80"]))
        & (
            ((r.start == 100) & (r.stop == 400) & (r.temperature != "all"))
            | ((r.start == 100) & (r.stop == 2000) & (r.temperature == "all"))
        )
    ].to_string(index=False)
)
print(
    df.query('m=="Toluene" and T==1 and i==2 and P==100')[
        ["id", "raw", "W80", "D80_256", "L80", "floor"]
    ]
)
