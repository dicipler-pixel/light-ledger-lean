from sample import *
import pandas as pd
from collections import defaultdict

trace = pd.read_csv("log-audit.csv")
P = defaultdict(list)
for n in sorted(z.namelist()):
    if "/Spectra/Data/" not in n or "_T=" not in n or not n.endswith(".dat"):
        continue
    if n.endswith("_Note.dat"):
        assert not z.read(n)
        continue
    mol = n.split("/")[3]
    j = int(n.split("/")[-1][:3])
    r = {"Anisole": 1, "Toluene": 4}[mol]
    T, p = map(int, re.search("T=(-?[0-9]+)C_p=([0-9]+)", n).groups())
    row = trace[(trace.molecule == mol) & (trace.trial == r) & (trace.id == j)].iloc[0]
    assert (row["T"], row.P) == (T, p), (n, row)
    x = np.loadtxt(
        io.BytesIO(z.read(n)), skiprows=3 if "024B" in n else 2, usecols=range(11)
    )
    wav, y = x[:, 0], x[:, 1:]
    assert y.shape == (2038, 10) and y.min() >= 0 and np.all(y == y.astype(int)), (
        n,
        y.shape,
        y.min(),
        np.sum(y % 1 != 0),
        np.min(np.diff(wav)),
    )
    if not P:
        axis = wav
    assert np.all(wav == axis)
    P[mol, T, p].append((n, y, row.W))


def prob(y):
    a = y.sum(1)
    return a / a.sum()


def tv(a, b):
    return abs(a - b).sum() / 2


def assess(mask, suffix):
    F = {}
    rows = []
    out = []
    for (m, t, p), v in sorted(P.items()):
        v.sort(key=lambda r: r[0].split("/")[-1][3] != "_")
        for k, (n, Y, W) in enumerate(v):
            y = Y[mask]
            s = prob(y)
            oe = tv(prob(y[:, 0::2]), prob(y[:, 1::2]))
            fl = tv(prob(y[:, :5]), prob(y[:, 5:]))
            if not k:
                F[m, t, p] = s, W, oe, fl, y.sum()
            rows.append([m, t, p, n, k, W, y.sum(), oe, fl, tv(s, F[m, t, p][0])])
    assert len(F) == 80 and len(rows) == 96
    df = pd.DataFrame(
        rows,
        columns=[
            "molecule",
            "T",
            "P",
            "source",
            "alternate",
            "W",
            "sum",
            "oddEven",
            "firstLast",
            "TVfromMain",
        ],
    )
    df.to_csv("spectra-" + suffix + ".csv", index=False)
    for m in ["Toluene", "Anisole"]:
        for t in sorted(set(t for a, t, p in F if a == m)):
            a, b = [F[m, t, p] for p in [100, 2000]]
            out.append(
                [
                    m,
                    t,
                    tv(a[0], b[0]),
                    max(a[2], b[2]),
                    max(a[3], b[3]),
                    b[1] - a[1],
                    b[4] / a[4],
                ]
            )
        x = df[(df.molecule == m) & (df.alternate != 0)]
        if len(x):
            print(
                "alternate vs main",
                suffix,
                len(x),
                x.TVfromMain.min(),
                x.TVfromMain.median(),
                x.TVfromMain.max(),
            )
    h = pd.DataFrame(
        out,
        columns=[
            "molecule",
            "T",
            "endpointTV",
            "maxOddEven",
            "maxFirstLast",
            "deltaW",
            "countRatio",
        ],
    )
    h.to_csv("contrast-" + suffix + ".csv", index=False)
    print(suffix, h.groupby("molecule").median().to_string())
    print(
        "outside both technical comparisons",
        h[h.endpointTV > h[["maxOddEven", "maxFirstLast"]].max(axis=1)]
        .groupby("molecule")
        .size(),
    )


print(
    axis[0],
    axis[-1],
    "nonincreasing transitions",
    [(i, axis[i], axis[i + 1]) for i in np.where(np.diff(axis) <= 0)[0]][:5],
)
assess(axis > 0, "all")
assess((axis >= 270) & (axis <= 340), "central")
