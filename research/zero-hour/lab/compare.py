import csv, numpy as np, re, decimal
from pathlib import Path

# Numeric cross-check of the same public files.
r = [
    ("G", "5000", "513", "26,282", "1689.45312"),
    ("G", "2500", "257", "24,840", "1240.23442"),
    ("G", "7500", "769", "26,880", "1962.89062"),
    ("G-MUA", "5000", "513", "106,192", "1992.18747"),
    ("G-MUA", "2500", "257", "98,858", "1406.24997"),
    ("G-MUA", "7500", "769", "108,763", "2304.68747"),
    ("R", "5000", "512", "37,851", "2285.15625"),
    ("R", "2500", "256", "34,522", "1503.90625"),
    ("R", "7500", "768", "39,322", "2832.03125"),
    ("R-MUA", "5000", "103", "28,405", "3369.1406"),
    ("R-MUA", "2500", "52", "22,476", "1904.2969"),
    ("R-MUA", "7500", "154", "31,085", "4589.8438"),
]
assert len(r) == 12
q = {(a["condition"], a["horizon"]): a for a in csv.DictReader(open("dot-scores.csv"))}
for k, h, bins, N, w in r:
    d = q[k, h]
    assert abs(float(w) - float(d["W"])) < 1e-8 and int(N.replace(",", "")) == int(
        d["counts"]
    )
    x, y = np.loadtxt("search/18283453_PL_DC_" + k + ".txt").T
    j = np.argmax(y)
    assert np.sum(x[j:] - x[j] <= int(h)) == int(bins)
print("12/12 counts, retained samples and cumulative widths checked")
v = [
    "0.0465128128568741",
    "-0.00675171901499840",
    " 0.0142814351318605",
    " 0.0328699502360977",
]
for a, row in zip(v, csv.DictReader(open("joint.csv"))):
    assert abs(float(a) - float(row["late_gap"])) < 1e-14
print("4/4 median-cut contrasts agree within 1e-14")
m = np.loadtxt("search/7938744_fig1c.dat")
x = m[:, 1:]
fano = np.median(x.var(1) / x.mean(1))
p = x.sum(0)[None, :] * x.sum(1)[:, None] / x.sum()
pearson = np.sum((x - p) ** 2 / p)
assert round(pearson, 8) == 3931.09657347 and round(fano, 12) == 0.339893695288
print("Pearson and median variance/mean match", pearson, fano)
