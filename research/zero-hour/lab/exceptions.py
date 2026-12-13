from score import *


def audit(filename):
    q = np.load(filename)["q"].astype(int)
    w = q[:, :, 4] - q[:, :, 0]
    z = {k: w[v].sum(0) * (mult // len(v)) for k, v in groups.items()}
    print(filename)
    for m in ["Toluene", "Anisole"]:
        pairs = sorted([(r, t) for l, r, t, j in z if j == 100 and l == m])
        delta = np.vstack([z[m, r, t, 2000] - z[m, r, t, 100] for r, t in pairs])
        rate = (delta[:, 1:] < 0).sum(axis=0)
        print(
            m,
            "all smaller",
            sum(rate == len(pairs)),
            "out of",
            len(rate),
            "min",
            min(rate),
        )
        print(
            "weakest 3",
            sorted(
                [(np.mean(v[1:] < 0).item(), r, t) for (r, t), v in zip(pairs, delta)]
            )[:3],
        )
        print("ties", np.sum(delta[:, 1:] == 0), "reversals", np.sum(delta[:, 1:] > 0))


for filename in ["bins.npz", "gate100.npz", "gate200.npz"]:
    if pathlib.Path(filename).exists():
        audit(filename)
