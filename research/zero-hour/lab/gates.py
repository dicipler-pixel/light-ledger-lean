from sample import *

irf = read(next(n for n in z.namelist() if n.endswith("IRF.txt")))
j = irf.argmax()
assert j == 825
p = pathlib.Path("gated")
p.mkdir(exist_ok=True)
start = time.monotonic()
for i, n in enumerate(names):
    y = read(n)
    for H, N in [(100, 15000), (200, 20000)]:
        a = y[j : j + 1 + H * 1024 // 125]
        assert a.sum() >= N
        out = p / f"{H}_{i:03d}.npy"
        if not out.exists():
            rng = np.random.default_rng([19273, i, H])
            v = [quant(a[None, :])]
            for k in range(100):
                v.append(
                    quant(
                        rng.multivariate_hypergeometric(
                            a, N, size=100, method="marginals"
                        )
                    )
                )
            np.save(out, np.vstack(v))
    if i % 5 == 0:
        print(i + 1, round(time.monotonic() - start, 1), flush=True)
for H in (100, 200):
    w = np.array([np.load(p / f"{H}_{i:03d}.npy") for i in range(len(names))])
    assert w.shape == (293, 10001, 5)
    np.savez_compressed(f"gate{H}.npz", q=w)
print("complete", time.monotonic() - start)
