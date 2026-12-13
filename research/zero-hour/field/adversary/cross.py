from check import z, read, df, peak, np, pd
from collections import defaultdict

d = defaultdict(list)
for j, n in enumerate(sorted(n for n in z.namelist() if n.endswith(".spc.txt"))):
    r = df.iloc[j]
    if r.m != "Toluene":
        continue
    y = read(n)
    d[r.i, r["T"], r.P].append(y)


def sweeps(base):
    f = {
        k: np.mean([y[base:].cumsum() / y[base:].sum() for y in traces], 0)
        for k, traces in d.items()
    }
    rows = []
    for lo, hi in [(100, 400), (100, 2000), (800, 2000)]:
        for i, t, _ in sorted(k for k in f if k[-1] == lo):
            z = f[i, t, hi] - f[i, t, lo]
            rows.append(
                [
                    i,
                    t,
                    lo,
                    hi,
                    base,
                    z.min(),
                    z.max(),
                    z.argmin(),
                    z.argmax(),
                    *[
                        z[peak - base + round(j * 1024 / 125) - 1]
                        for j in [5, 10, 20, 30, 50, 75, 100, 150, 200, 300]
                    ],
                ]
            )
    return rows


res = pd.DataFrame(
    sweeps(0) + sweeps(peak),
    columns=[
        "i",
        "T",
        "low",
        "high",
        "base",
        "min",
        "max",
        "argmin",
        "argmax",
        "t5",
        "t10",
        "t20",
        "t30",
        "t50",
        "t75",
        "t100",
        "t150",
        "t200",
        "t300",
    ],
)
res.to_csv("cross.csv", index=False)
for lo, hi in [(100, 400), (100, 2000), (800, 2000)]:
    a = res[(res.low == lo) & (res.high == hi) & (res.base == 0)]
    print(lo, hi, a.groupby("T").median().round(4).to_string())
    print(a[a["T"] <= 1].iloc[:, 9:].lt(0).sum().tolist())
