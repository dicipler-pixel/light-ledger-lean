import json, pathlib, hashlib, csv, numpy as np
from scipy.io import loadmat

f = pathlib.Path("search")
k = "fig5.mat"
p = f / ("12746235_" + k)
entry = json.load(open(f / "12746235"))
assert "md5:" + hashlib.md5(p.read_bytes()).hexdigest() == next(
    x["checksum"] for x in entry["files"] if x["key"] == k
)
d = loadmat(p, squeeze_me=True)
x, y = d["x5d"], d["y5d"]
idx = np.argsort(x)
x = x[idx]
y = y[idx]
assert len(x) == len(y) == 6 and np.all(np.diff(x) > 0)
with open("field.csv", "w") as g:
    w = csv.writer(g)
    w.writerow(["B_T", "analyzer_amplitude_V"])
    w.writerows(zip(x, y))
print(
    "all settings ascending", np.all(np.diff(y) > 0), "amplitude change", y[-1] - y[0]
)
print("fractional gain vs nonzero baseline", y[-1] / y[0] - 1)
print(
    "excluded derived curves: missing y5b channels",
    [np.where(~np.isfinite(d["y5b_" + str(i)]))[0].tolist() for i in [1, 2, 3]],
)
