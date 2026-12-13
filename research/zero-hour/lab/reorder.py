"""Exploratory sensitivity after low Pearson residual in the integer export.
Shuffle whole columns. Each column's entries move together with its total."""

import numpy as np, csv

x = np.loadtxt("search/7938744_fig1c.dat")
w = x[:, 0]
y = x[:, 1:]
fano = y.var(1) / y.mean(1)
c = y.sum(0)
long = y[w >= 436.30].sum(0)
t = 2 * np.arange(y.shape[1])
b = t - t.mean()
b = b / (b @ b)
centroid = (w - 436.3) @ y / c * 1000


def stats(q):
    a = long[q[:, :75]].sum(1)
    z = c[q[:, :75]].sum(1)
    return np.c_[(long.sum() - a) / (c.sum() - z) - a / z, (centroid[q] * b).sum(1)]


rng = np.random.default_rng(231201)
actual = stats(np.arange(150)[None, :])[0]
print("row fano percentiles 0 25 50 75 100", np.percentile(fano, [0, 25, 50, 75, 100]))
print("column sum var / mean", np.var(c) / np.mean(c))
print("observed half-split and centroid slope", actual)
res = np.vstack(
    [
        stats(rng.permuted(np.tile(np.arange(150), (1000, 1)), axis=1))
        for j in range(1000)
    ]
)
print("extremes per million, absolute", np.sum(abs(res) >= abs(actual) - 1e-14, axis=0))
print("95 percent reference interval", np.quantile(res, [0.025, 0.975], axis=0))
# Four 2×2 tables within disjoint ranges or frame sets are not independent experiments.
print("centroid span in pm", np.ptp(centroid))
