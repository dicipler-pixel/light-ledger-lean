from pathlib import Path
import numpy as np, csv

# Alternate definition seen in the independent audit. Find first downward threshold.
with open("height.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(
        ["condition", "horizon", "at90", "at10", "height_width", "interpolated_width"]
    )
    for k in ["G", "G-MUA", "R", "R-MUA"]:
        t, y = np.loadtxt("search/18283453_PL_DC_" + k + ".txt").T
        i = y.argmax()
        t = t[i:] - t[i]
        y = y[i:]
        for H in [2500, 5000, 7500]:

            def cross(q):
                a = np.flatnonzero((t <= H) & (y * 10 <= q * y[0]))
                if not len(a):
                    return np.nan, np.nan
                j = a[0]
                return t[j], t[j - 1] + (t[j] - t[j - 1]) * (
                    y[j - 1] - q * y[0] / 10
                ) / (y[j - 1] - y[j])

            a, b = cross(9)
            c, d = cross(1)
            w.writerow([k, H, a, c, c - a, d - b])
