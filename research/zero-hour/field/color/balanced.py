"""Post hoc deterministic stress test on nonexclusive two-fold detector histograms."""

import csv, zipfile, io, itertools, json, hashlib, platform
from pathlib import Path
from fractions import Fraction as F

print(platform.python_version())
assert (
    hashlib.md5(Path("dataset.zip").read_bytes()).hexdigest()
    == "65c4046f9f891c44532aa429353341a4"
)
Z = zipfile.ZipFile("dataset.zip")
obs = {}
for path in Z.namelist():
    if "Data_Measurement_Basis_" not in path:
        continue
    state = "minus" if "minus" in path else "plus"
    basis = path[-6:-4]
    a = list(csv.reader(io.StringIO(Z.read(path).decode())))
    assert a[0][5:11] == [
        "Coinc_T1_T2",
        "Coinc_T1_R1",
        "Coinc_T1_R2",
        "Coinc_R1_T2",
        "Coinc_R1_R2",
        "Coinc_T2_R2",
    ]
    for i, row in enumerate(a[1:]):
        q = [F(x) for x in row[1:]]
        assert all(x.denominator == 1 and x >= 0 for x in q)
        singles = tuple(map(int, q[:4]))
        y = tuple(int(q[j]) for j in [5, 9, 4, 8, 6, 7])
        cap = tuple(min(y[j], y[j + 1]) for j in [0, 2, 4])
        obs[basis, state, i] = (singles, y, cap)
assert len(obs) == 1188


def values(keys):
    L = [obs[k] for k in keys]
    K = min(sum(cap) for s, y, cap in L)
    print("common K", K)
    for key, (s, y, cap) in zip(keys, L):
        u, v, w = cap
        low = max(0, K - u)
        high = min(v + w, K)
        # independently construct endpoint pair vectors, check every retained degree.
        for m in [low, high]:
            z = [K - m] * 2 + [min(m, v)] * 2 + [max(0, m - v)] * 2
            assert all(0 <= i <= j for i, j in zip(z, y))
            assert all(
                sum(z[j] for j in incident) == K
                for incident in [(0, 2, 4), (0, 3, 5), (1, 2, 5), (1, 3, 4)]
            )
        print(
            *key,
            "raw",
            sum(y[2:]),
            sum(y),
            "interval",
            low,
            high,
            round(low / K, 6),
            round(high / K, 6),
            "retained",
            round(2 * K / sum(y), 4),
        )
        yield (*key, K, *cap, low, high, low / K, high / K, 2 * K / sum(y))


keys = [("HH", "minus", j) for j in [0, 49, 98]]
h = list(values(keys))
keys = [
    (b, "minus", j) for b in ["HH", "DD", "DA", "HV", "AA", "VV"] for j in [0, 49, 98]
]
m = list(values(keys))
print(
    "worst center",
    max(x[-2] for x in m if x[2] == 49),
    "worst edge",
    min(x[-3] for x in m if x[2] != 49),
)
keys = [
    (b, s, j)
    for b in ["HH", "DD", "DA", "HV", "AA", "VV"]
    for s in ["plus", "minus"]
    for j in range(99)
]
with open("balanced.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "basis",
            "state",
            "i",
            "K",
            "cap_same",
            "cap_TT_RR",
            "cap_TR_RT",
            "min_cross_units",
            "max_cross_units",
            "min_fraction",
            "max_fraction",
            "kept_over_raw",
        ]
    )
    w.writerows(values(keys))
