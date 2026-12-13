"""Independent four-channel readout. Run in map with Python 3 and NumPy, SciPy."""

import zipfile, csv, io, json, math, itertools, hashlib
import numpy as np
from scipy.optimize import linprog

f = "color/dataset.zip"
assert (
    hashlib.md5(open(f, "rb").read()).hexdigest() == "65c4046f9f891c44532aa429353341a4"
)
z = zipfile.ZipFile(f)
out = {}
D = ["T1", "R1", "T2", "R2"]
edges = list(itertools.combinations(range(4), 2))
M = np.array([[int(i in e) for e in edges] for i in range(4)])
cross = np.array([0, 1, 1, 1, 1, 0])
for p in z.namelist():
    if not p.split("/")[-1].startswith("Data_Measurement_Basis_"):
        continue
    label = ("−" if "_minus_" in p else "+") + p[-6:-4]
    x = []
    for r in csv.DictReader(io.StringIO(z.read(p).decode())):

        def asint(v):
            y = float(v)
            assert y.is_integer() and y >= 0
            return int(y)

        a = [asint(r["Counts_" + i]) for i in D]
        b = [asint(r["Coinc_" + D[i] + "_" + D[j]]) for i, j in edges]
        # perfect matchings A=01,23, B=02,13, C=03,12
        q = [math.sqrt(b[i] * b[5 - i]) for i in range(3)]
        h = [min(b[i], b[5 - i]) for i in range(3)]
        x.append(
            dict(
                mm=round(float(r["Position_mm"]), 6),
                a=a,
                b=b,
                h=h,
                frac=sum(b[1:5]) / sum(b),
                g=1 - q[0] / sum(q),
            )
        )
    assert len(x) == 99
    out[label] = x
assert len(out) == 12
K = min(sum(r["h"]) for x in out.values() for r in x)
print("Global K", K)
# Numerical LP across all rows, exact integer endpoints independently certified below.
for name, x in sorted(out.items()):
    for r in x:
        u, v, w = r["h"]
        L = max(0, K - u)
        H = min(K, v + w)
        assert L <= H
        for s, m in [(1, L), (-1, H)]:
            a, b, c = K - m, min(m, v), max(0, m - v)
            y = np.array([a, b, c, c, b, a])
            assert (
                np.all(M @ y == K)
                and np.all(y >= 0)
                and np.all(y <= r["b"])
                and cross @ y == 2 * m
            )
            fit = linprog(
                s * cross,
                A_eq=M,
                b_eq=[K] * 4,
                bounds=list(zip([0] * 6, r["b"])),
                method="highs",
            )
            assert fit.success and abs(fit.fun - 2 * m * s) < 1e-5
        r.update(l=L / K, hmax=H / K)
    a, b, c = [x[j] for j in [0, 49, 98]]
    print(
        name,
        "frac",
        *[round(r["frac"], 4) for r in [a, b, c]],
        "gain cancel",
        *[round(r["g"], 4) for r in [a, b, c]],
        "single max",
        round(max(abs(i - j) * 2 / (i + j) for i, j in zip(a["a"], b["a"])), 5),
    )
for s in ["−", "+"]:
    for radius in [0, 1, 2, 4, 8, 12, 16, 20, 24]:
        e = [
            r
            for n, x in out.items()
            if n.startswith(s)
            for i, r in enumerate(x)
            if min(i, 98 - i) <= radius
        ]
        c = [
            r
            for n, x in out.items()
            if n.startswith(s)
            for i, r in enumerate(x)
            if abs(i - 49) <= radius
        ]
        hi, lo = (c, e) if s == "+" else (e, c)
        print(
            s,
            radius,
            "low max",
            round(max(r["hmax"] for r in lo), 5),
            "high min",
            round(min(r["l"] for r in hi), 5),
            "gain gap",
            round(min(r["g"] for r in hi) - max(r["g"] for r in lo), 5),
        )
json.dump(
    dict(K=K, data=out),
    open("doors.json", "w"),
    ensure_ascii=False,
    separators=(",", ":"),
)
# Hold the scale fixed across every minus scan, including the 576 off-anchor rows.
import csv

with open("robust.csv", "w") as f:
    wr = csv.writer(f)
    wr.writerow(
        [
            "subset",
            "K",
            "radius",
            "center_max",
            "edge_min",
            "guaranteed_gap",
            "gain_corrected_gap",
        ]
    )
    for target in ["−", "+", "all"]:
        sets = [x for n, x in out.items() if target == "all" or n.startswith(target)]
        k = min(sum(r["h"]) for x in sets for r in x)
        for x in sets:
            for r in x:
                u, v, w = r["h"]
                for sign, score in [(1, max(0, k - u)), (-1, min(k, v + w))]:
                    co = min(v, score)
                    y = np.array([k - score, co, score - co, score - co, co, k - score])
                    assert min(y) >= 0 and np.all(y <= r["b"]) and np.all(M @ y == k)
                    if target != "all":
                        fit = linprog(
                            sign * cross,
                            A_eq=M,
                            b_eq=[k] * 4,
                            bounds=[(0, hi) for hi in r["b"]],
                            method="highs",
                        )
                        assert fit.success and abs(fit.fun - 2 * score * sign) < 1e-5
                if target != "all":
                    r.update(L=max(0, k - u) / k, U=min(k, v + w) / k)
        print(
            "class",
            target,
            k,
            "retention",
            min(2 * k / sum(r["b"]) for x in sets for r in x),
            max(2 * k / sum(r["b"]) for x in sets for r in x),
        )
        for j in range(25):
            c = [r for x in sets for i, r in enumerate(x) if abs(i - 49) <= j]
            e = [r for x in sets for i, r in enumerate(x) if min(i, 98 - i) <= j]
            u = min(k, max(sum(r["h"][1:]) for r in c))
            l = max(0, k - max(r["h"][0] for r in e))
            wr.writerow(
                [
                    target,
                    k,
                    j,
                    u,
                    l,
                    (l - u) / k,
                    min(r["g"] for r in e) - max(r["g"] for r in c),
                ]
            )
json.dump(
    dict(K=K, data=out),
    open("doors.json", "w"),
    ensure_ascii=False,
    separators=(",", ":"),
)
