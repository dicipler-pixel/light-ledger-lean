from pathlib import Path
import json, numpy as np, hashlib, time, csv
from scipy.stats import random_table

p = Path("search/7938744_fig1c.dat")
record = json.load(open("search/7938744"))
assert "md5:" + hashlib.md5(p.read_bytes()).hexdigest() == next(
    a["checksum"] for a in record["files"] if a["key"] == "fig1c.dat"
)
raw = np.loadtxt(p)
wl = raw[:, 0]
x = raw[:, 1:].astype(np.int64)
assert (
    np.array_equal(x, raw[:, 1:])
    and x.shape == (78, 150)
    and x.min() >= 0
    and np.all(np.diff(wl) > 0)
)
r = x.sum(1)
c = x.sum(0)
n = x.sum()
mean = np.outer(r, c) / n
long = wl >= 436.30
timebin = np.arange(len(c)) * 2.0
cc = timebin - timebin.mean()
coef = cc / np.sum(cc**2)


def stat(y):
    z = (y - mean) / np.sqrt(mean)
    b = y[:, long, :].sum(axis=1)
    moment = ((wl - 436.3)[None, :, None] * y).sum(1) / c
    return np.column_stack(
        [
            (z * z).sum((1, 2)),
            b[:, 75:].sum(1) / c[75:].sum() - b[:, :75].sum(1) / c[:75].sum(),
            np.sum(moment * coef, axis=1) * 1e3,
            (z[:, :, 1:] * z[:, :, :-1]).sum((1, 2)),
        ]
    )


actual = stat(x[None, :, :])[0]
print(
    "shape N and observed stats",
    x.shape,
    n,
    actual,
    "wavelength min-max nm",
    wl[0],
    wl[-1],
    "expected min",
    mean.min(),
    flush=True,
)
rng = np.random.default_rng(713513)
z = (x - mean) / np.sqrt(mean)
pairs = z.T @ z
perms = []
samples = []
t = time.monotonic()
for k in range(1000):
    y = random_table.rvs(r, c, size=100, method="patefield", random_state=rng)
    assert np.all(y.sum(1) == c) and np.all(y.sum(2) == r)
    samples.append(stat(y))
    q = rng.permuted(np.tile(np.arange(150), (100, 1)), axis=1)
    perms.append(pairs[q[:, 1:], q[:, :-1]].sum(1))
    if (k + 1) % 100 == 0:
        print("checked", 100 * (k + 1), time.monotonic() - t, flush=True)
test = np.column_stack([np.vstack(samples), np.hstack(perms)])
obs = np.r_[actual, actual[-1]]
with open("frames-results.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "test",
            "observed",
            "null_q025",
            "null_median",
            "null_q975",
            "extreme",
            "R",
            "p_plus_one",
        ]
    )
    for j, label in enumerate(
        [
            "Pearson",
            "late-minus-early long share",
            "centroid slope pm/s",
            "serial fixed margins",
            "serial reorder columns",
        ]
    ):
        a = test[:, j]
        extreme = np.count_nonzero(
            (abs(a) >= abs(obs[j]) - 1e-14) if j in [1, 2] else (a >= obs[j] - 1e-10)
        )
        row = [
            label,
            obs[j],
            *np.quantile(a, [0.025, 0.5, 0.975]),
            int(extreme),
            len(a),
            (1 + extreme) / (1 + len(a)),
        ]
        print(*row)
        w.writerow(row)
np.savetxt(
    "frames-observed.csv",
    np.c_[timebin, c, x[long].sum(0) / c, (wl @ x) / c],
    delimiter=",",
    header="relative_frame_time_s,frame_sum,long_share,centroid_nm",
    comments="",
)
