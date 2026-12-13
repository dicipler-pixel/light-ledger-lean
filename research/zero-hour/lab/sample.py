import numpy as np, zipfile, glob, re, hashlib, io, time, csv, pathlib, sys
from collections import Counter

Z = pathlib.Path("Beuting2020_ApplPhysB_Raw-data.zip")
assert hashlib.md5(Z.read_bytes()).hexdigest() == "d32fb8b08d2585c7d05c7b4d994457d3"
z = zipfile.ZipFile(Z)
names = sorted(n for n in z.namelist() if n.endswith(".spc.txt"))
assert len(names) == 293


def key(n):
    m, r = n.split("/")[3:5]
    t, p = map(int, re.search(r"T=(-?\d+)C_p=(\d+)", n).groups())
    return m, int(r[-1]), t, p


def read(n):
    x, y = np.loadtxt(io.BytesIO(z.read(n)), delimiter=",").T
    assert (
        (y >= 0).all()
        and np.equal(y, y.astype(int)).all()
        and (x == np.arange(len(y)) * 125 / 1024).all()
    )
    return y.astype(int)


def quant(a):
    s = a.cumsum(axis=1)
    return np.array(
        [np.argmax(s * 100 >= q * s[:, [-1]], axis=1) for q in [10, 25, 50, 75, 90]],
        dtype="int16",
    ).T


if __name__ == "__main__":
    R = 10000
    start = time.monotonic()
    part = pathlib.Path("cache")
    part.mkdir(exist_ok=True)
    with open("manifest.csv", "w") as out:
        w = csv.writer(out)
        w.writerow(
            [
                "index",
                "molecule",
                "trial",
                "degC",
                "mbar",
                "detections",
                "name",
                "sha256",
            ]
        )
        for i, n in enumerate(names):
            y = read(n)
            assert y.sum() >= 20000
            w.writerow([i, *key(n), y.sum(), n, hashlib.sha256(z.read(n)).hexdigest()])
            file = part / f"{i:03d}.npy"
            if not file.exists():
                rng = np.random.default_rng([20261213, i])
                a = np.vstack(
                    [quant(y[None, :])]
                    + [
                        quant(
                            rng.multivariate_hypergeometric(
                                y, 20000, size=100, method="marginals"
                            )
                        )
                        for _ in range(R // 100)
                    ]
                )
                assert a.shape == (R + 1, 5)
                np.save(file, a)
            if i % 5 == 0:
                print(
                    "finished",
                    i + 1,
                    "seconds",
                    round(time.monotonic() - start, 1),
                    flush=True,
                )
    np.savez_compressed(
        "bins.npz",
        q=np.array([np.load(part / f"{i:03d}.npy") for i in range(len(names))]),
    )
    print("complete", time.monotonic() - start)
