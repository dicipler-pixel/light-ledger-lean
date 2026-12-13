"""Independent exact-decimal check and an exploratory salt comparison."""

import csv
from decimal import Decimal as D
import numpy as np

x = list(csv.reader(open("eth/fig3a.csv")))
for q in [15, 17, 19]:
    cols = [j for j, v in enumerate(x[0]) if j and abs(D(v) - q) <= D(".4")]
    rows = [sum(D(r[j]) for j in cols) for r in x[1:]]
    print(q, cols[0], cols[-1], rows[0], rows[5], rows[5] / rows[0])
    for r in csv.DictReader(open("bands.csv")):
        if int(r["harmonic"]) == q and r["halfwidth"] == "0.4":
            i = [D(v[0]) for v in x[1:]].index(D(r["M"]))
            assert abs(D(r["sum"]) - rows[i]) < D("0.000001")
s = [
    "ED2a_H2O",
    "ED2a_NaF",
    "ED2b_NaCl",
    "ED2c_NaBr",
    "ED2d_NaI",
    "ED3b_NaCl",
    "ED3b_KCl",
]
with open("salts.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(
        ["salt_export", "halfwidth_eV", "H11", "H13", "H15", "H17", "H19", "H21"]
    )
    for p in s:
        x, y = np.loadtxt("eth/" + p + ".txt", delimiter=",", skiprows=1).T
        for h in [0.15, 0.25, 0.35]:
            vals = [y[abs(x - 1239.84 * q / 1800) <= h].max() for q in range(11, 22, 2)]
            if h == 0.25:
                print(p, np.round(vals, 4))
            w.writerow([p, h, *vals])
