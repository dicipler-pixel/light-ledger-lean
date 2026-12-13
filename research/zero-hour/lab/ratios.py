from score import *


def measure(filename):
    q = np.load(filename)["q"].astype(np.int64)
    # resolutions approx 1e-12, floats only for Monte Carlo, full observation cross-check by scale.py
    f = (q[:, :, 3] - q[:, :, 1]) / (q[:, :, 4] - q[:, :, 0])
    print(filename)
    for m in ("Toluene", "Anisole"):
        z = {
            (j, t, P): f[v].mean(axis=0)
            for (mol, j, t, P), v in groups.items()
            if mol == m
        }
        u = np.vstack([z[r, t, 2000] - x for (r, t, P), x in z.items() if P == 100])
        print(m, "positive", srow((u > 0).sum(0)))
        for typ in ["same", "different"]:
            vals = []
            ties = []
            for r, t, P in sorted(z):
                if P not in [100, 2000]:
                    continue
                train = [
                    [
                        v
                        for (j, k, b), v in z.items()
                        if j != r and (t == k) == (typ == "same") and b == s
                    ]
                    for s in [100, 2000]
                ]
                if not all(train):
                    continue
                a, b = [np.median(v, axis=0) for v in train]
                gap = abs(z[r, t, P] - a) - abs(z[r, t, P] - b)
                vals.append(
                    0.5
                    + 0.5
                    * np.where(abs(gap) < 1e-12, 0, np.sign(gap))
                    * (1 if P == 2000 else -1)
                )
            print(typ, len(vals), [float(x) for x in srow(np.sum(vals, 0))])


for name in ["bins.npz", "gate100.npz", "gate200.npz"]:
    if pathlib.Path(name).exists():
        measure(name)
