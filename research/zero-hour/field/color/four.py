import zipfile, csv, hashlib, json, sys
from pathlib import Path
from statistics import median
from fractions import Fraction as F

print(sys.version)
path = "dataset.zip"
assert (
    "md5:" + hashlib.md5(Path(path).read_bytes()).hexdigest()
    == json.load(open("meta.json"))["files"][0]["checksum"]
)
z = zipfile.ZipFile(path)
names = ["T1", "R1", "T2", "R2"]
pairs = [
    ("T1", "R1"),
    ("T2", "R2"),
    ("T1", "T2"),
    ("T1", "R2"),
    ("R1", "T2"),
    ("R1", "R2"),
]


def load(b, s):
    (name,) = [
        n for n in z.namelist() if "_" + s + "_" in n and n.endswith("_" + b + ".csv")
    ]
    rows = list(csv.DictReader(z.read(name).decode().splitlines()))
    assert len(rows) == 99 and len(rows[0]) == 16
    return rows


def counts(d):
    x = [F(d["Counts_" + k]) for k in names]
    y = [F(d["Coinc_" + i + "_" + j]) for i, j in pairs]
    assert all(q.denominator == 1 and q >= 0 for q in x + y)
    return x, y


def tv(x, y):
    return sum(abs(i / sum(x) - j / sum(y)) for i, j in zip(x, y)) / 2


def contrast(basis, test, i, j, d, e):
    x, y = counts(d)
    u, v = counts(e)
    gap = max(2 * abs(r - s) / (r + s) for r, s in zip(x, u))

    def rescale(x, y):
        return [
            q / (x[names.index(f)] * x[names.index(g)]) for q, (f, g) in zip(y, pairs)
        ]

    a = dict(
        basis=basis,
        test=test,
        i=i,
        j=j,
        pos_a=d["Position_mm"],
        pos_b=e["Position_mm"],
        gap=float(gap),
        tv_singles=float(tv(x, u)),
        tv_six=float(tv(y, v)),
        tv_scaled=float(tv(rescale(x, y), rescale(u, v))),
        tv_cross=float(tv(y[2:], v[2:])),
        across_a=float(sum(y[2:]) / sum(y)),
        across_b=float(sum(v[2:]) / sum(v)),
    )
    for k, X, Y in [("a", x, y), ("b", u, v)]:
        for f, r in zip(names, X):
            a[k + "_" + f] = int(r)
        for (f, g), r in zip(pairs, Y):
            a[k + "_" + f + "_" + g] = int(r)
    return a


out = []
for b in ["HH", "DD", "AA", "DA", "HV", "VV"]:
    p = load(b, "plus")
    m = load(b, "minus")
    assert all(r["Position_mm"] == s["Position_mm"] for r, s in zip(p, m))
    cross = [
        contrast(b, "plus_minus", i, i, r, s) for i, (r, s) in enumerate(zip(p, m))
    ]
    out += cross

    def show(q):
        print(
            q["basis"],
            q["test"],
            q["i"],
            q["j"],
            q["pos_a"],
            q["pos_b"],
            *(
                round(q[k], 5)
                for k in [
                    "gap",
                    "tv_singles",
                    "tv_six",
                    "tv_scaled",
                    "tv_cross",
                    "across_a",
                    "across_b",
                ]
            ),
        )

    for k in [0, 49, 98]:
        show(cross[k])
    print("closest")
    show(min(cross, key=lambda q: q["gap"]))
    for k in [1, 2, 5, 10]:
        u = [q["tv_six"] for q in cross if q["gap"] <= k / 100]
        print("cut", k, len(u), median(u) if u else None)
    for s, rows in [("plus", p), ("minus", m)]:
        for k in [0, 98]:
            q = contrast(b, s, 49, k, rows[49], rows[k])
            out.append(q)
            show(q)
with open("contrasts.csv", "w") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)
