from sample import *
from fractions import Fraction as F
from collections import defaultdict
from statistics import median, mean
from itertools import combinations

vals = defaultdict(list)
for n in names:
    y = read(n)
    a, b, c, d, e = map(int, quant(y[None, :])[0])
    vals[key(n)].append(
        [
            F(d - b, e - a),
            F(int(y[:400].sum()), int(y.sum())),
            F(int(y.sum())),
            F(int(y[-400:].sum()), int(y.sum())),
        ]
    )
for i, name in enumerate(["IQR/W", "pre-peak", "counts", "late"]):
    for m in ["Toluene", "Anisole"]:
        v = {
            (r, t, p): mean(row[i] for row in rows)
            for (mol, r, t, p), rows in vals.items()
            if m == mol
        }
        change = [v[r, t, 2000] - x for (r, t, p), x in v.items() if p == 100]
        print(
            m,
            name,
            "median jump",
            float(median(change)),
            "negative",
            sum(x < 0 for x in change),
            "positive",
            sum(x > 0 for x in change),
        )
        for test in ["same", "diff"]:
            scores = []
            for (r, t, p), x in v.items():
                if p not in (100, 2000):
                    continue
                tr = [
                    [
                        z
                        for (j, u, P), z in v.items()
                        if r != j and (u == t) == (test == "same") and P == q
                    ]
                    for q in [100, 2000]
                ]
                if not all(tr):
                    continue
                a, b = [abs(x - median(z)) for z in tr]
                scores.append(0.5 if a == b else int((a > b) == (p == 2000)))
            print(test, sum(scores), len(scores))
