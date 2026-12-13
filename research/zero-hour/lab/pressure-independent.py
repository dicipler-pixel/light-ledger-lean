# Deliberately separate scalar implementation. Standard library only.
import csv, zipfile, re, statistics, glob, collections, io, itertools
from fractions import Fraction as Q

raw = zipfile.ZipFile(glob.glob("Beuting*.zip")[0])
d = collections.defaultdict(list)
for path in raw.namelist():
    if not path.endswith(".spc.txt"):
        continue
    rate = [int(row[1]) for row in csv.reader(io.StringIO(raw.read(path).decode()))]
    assert len(rate) == 4096
    total = sum(rate)
    s = 0
    lo = None
    for i, r in enumerate(rate):
        s += r
        if lo is None and 10 * s >= total:
            lo = i
        if 10 * s >= 9 * total:
            break
    k = re.search(
        r"(Anisole|Toluene)/Trial (\d)/time traces/\d+_T=(-?\d+)C_p=(\d+)mbar", path
    )
    m, j, t, p = k.groups()
    d[m, int(j), int(t), int(p)].append(Q(i - lo) * Q(125, 1024))
assert len(d) == 280
D = {k: statistics.mean(v) for k, v in d.items()}
for m in ["Toluene", "Anisole"]:
    y = {k[1:]: v for k, v in D.items() if k[0] == m}
    curves = [
        [y[r, t, z] for z in sorted({a[2] for a in y})] for r, t, p in y if p == 100
    ]
    print(
        m,
        "strict",
        sum(all(x > z for x, z in zip(a, a[1:])) for a in curves),
        "median",
        statistics.median(a[-1] - a[0] for a in curves),
    )
    for rem in [0, 1]:
        pairs = [
            (u, v)
            for a in curves
            for u, v in itertools.combinations(a[rem : 8 - rem], 2)
        ]
        print(
            rem, len(pairs), sum(1 if u > v else 0.5 if u == v else 0 for u, v in pairs)
        )
    for keep in [False, True]:
        score = []
        for (r, t, p), v in y.items():
            if p in [100, 2000]:
                train = [
                    [
                        u
                        for (k, l, b), u in y.items()
                        if k != r and (t == l) == keep and a == b
                    ]
                    for a in [100, 2000]
                ]
                if all(train):
                    e = [abs(v - statistics.median(z)) for z in train]
                    score.append(
                        0.5 if e[0] == e[1] else int(e.index(min(e)) == int(p == 2000))
                    )
        print(keep, len(score), sum(score))
