"""Use only experimental figure exports for observation. Audit fitted quantities separately."""

import numpy as np, csv


def table(s, k=1):
    return np.loadtxt("eth/" + s, delimiter=",", skiprows=k)


D = table("fig3a.csv", 0)
H = D[0, 1:]
M = D[1:, 0]
Y = D[1:, 1:]
assert np.all(np.diff(H) > 0) and np.all(np.diff(M) > 0) and np.isfinite(Y).all()
print("matrix", Y.shape, "noninteger", np.sum(Y % 1 != 0))
k = np.flatnonzero(M == 0.8)[0]
with open("bands.csv", "w") as f:
    out = csv.writer(f)
    out.writerow(
        ["harmonic", "halfwidth", "channels", "M", "sum", "vsWater", "fraction_of_row"]
    )
    for w in [0.4, 0.1, 0.2, 0.3, 0.5, 0.75, 1]:
        for q in range(13, 34, 2):
            z = abs(H - q) <= w
            v = Y[:, z].sum(1)
            if q in (15, 17, 19):
                print(
                    "width",
                    w,
                    "harmonic",
                    q,
                    "0.8 / pure",
                    round(v[k] / v[0], 6),
                    "min M",
                    M[v.argmin()],
                )
            for i, u in enumerate(v):
                out.writerow([q, w, z.sum(), M[i], u, u / v[0], u / Y[i].sum()])
x, y = table("Fig3c_exp.txt").T
xe, ye = table("ED1_exp.txt").T
assert np.array_equal(x, xe)
assert np.max(abs(x[: len(M)] * 55.5 - M)) < 0.00005
print(
    "cross export mismatch",
    np.max(np.abs(y - ye - 1)),
    "at",
    x[np.argmax(np.abs(y - ye - 1))] * 55.5,
    "M",
)
print("Fig3c min", x[y.argmin()], y.min())
print("secondary fits, intercept fixed")
for source, vals in [("Fig3c", y), ("ED1", ye + 1)]:
    for lim in [1.3, 1.5, 2.0, 2.5]:
        f = x * 55.5 <= lim + 0.0001
        X = np.stack([x, x * x], axis=1)
        a, b = np.linalg.lstsq(X[f], vals[f] - 1, rcond=None)[0]
        pred = 1 + a * x + b * x * x
        print(
            source,
            lim,
            "n",
            sum(f),
            "amp",
            b**0.5,
            "interference",
            a / (2 * b**0.5),
            "minimum",
            1 - a * a / (4 * b),
            "x_min",
            -a / (2 * b),
            "pred high",
            pred[-2:],
            "observed",
            vals[-2:],
        )
        if lim == 1.5 and source == "Fig3c":
            with open("fit.csv", "w") as file:
                out = csv.writer(file)
                out.writerow(
                    ["molar_ratio", "M_approx", "meas", "prediction", "residual"]
                )
                out.writerows(zip(x, x * 55.5, vals, pred, vals - pred))
for k in ["ED1_fit", "Fig3c_fit"]:
    xf, yf = table(k + ".txt").T
    if k.startswith("Fig"):
        yf = yf - 1
    a, b = np.linalg.lstsq(np.stack([xf, xf * xf], axis=1), yf, rcond=None)[0]
    print(
        "exported curve",
        k,
        "A",
        b**0.5,
        "c",
        a / (2 * b**0.5),
        "phi",
        np.arccos(a / (2 * b**0.5)),
    )
print("ED9a angular jump test")
P = table("ED9a.csv", 0)
assert np.array_equal(P[1, 1:], table("ED9b_H2O.txt")[:, 1])
assert np.array_equal(P[-2, 1:], table("ED9b_NaCl.txt")[:, 1])
step = np.angle(np.exp(1j * np.diff(P[1:, 1:], axis=0)))
i, j = np.unravel_index(abs(step).argmax(), step.shape)
print(
    "largest circular step",
    P[i + 1, 0],
    P[i + 2, 0],
    P[0, j + 1],
    step[i, j],
    "all same step",
    step[i],
)
print("0 to 0.8", np.angle(np.exp(1j * (P[-2, 1:] - P[1, 1:]))))
q, phi, e = table("Fig3d.txt").T
n, t, err = table("Fig4a_delta_transit_NaCl.txt").T
c = 658.2119569 / 2.12
print("max errors if as", max(abs(c * (phi - phi[1]) - t)), max(abs(c * e - err)))
print("inferred binding energy from errors", 658.2119569 * e / err)
with open("slope.csv", "w") as f:
    out = csv.writer(f)
    out.writerow(
        [
            "axis",
            "weights",
            "first",
            "last",
            "points",
            "slope_rad_per_order",
            "slope_as_per_eV",
            "scaled_fit_SE_rad_per_order",
        ]
    )
    for name, h in [("export", q), ("integer", n)]:
        for mode, w in [("inverse variance", 1 / e), ("equal", np.ones_like(e))]:
            for i in range(5):
                for j in range(i + 5, 10):
                    s = slice(i, j)
                    p, C = np.polyfit(h[s], phi[s], 1, w=w[s], cov=True)
                    row = [
                        name,
                        mode,
                        h[i],
                        h[j - 1],
                        j - i,
                        p[0],
                        p[0] * c / (1239.84 / 1800),
                        C[0, 0] ** 0.5,
                    ]
                    out.writerow(row)
                    if j - i == 9 or (i == 1 and j == 8):
                        print(row)
