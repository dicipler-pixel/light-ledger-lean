"""q[file,draw,quantile]. Draw 0 contains all counts. The remaining rows are conditional redraws."""

from sample import *
import pandas as pd
from itertools import combinations
from scipy.stats import rankdata
import math

D = pd.read_csv("log-audit.csv", keep_default_na=False)
assert (D["index"] == np.arange(len(names))).all()
assert [tuple(r) for r in D[["molecule", "trial", "T", "P"]].values] == [
    key(n) for n in names
]
idx = ["molecule", "trial", "T", "P"]
groups = D.groupby(idx).indices
mult = math.lcm(*(len(v) for v in groups.values()))
p = [100, 200, 400, 600, 800, 1000, 1500, 2000]


def classify(z, mode):
    scores = []
    ties = []
    for r, t, P in sorted(z):
        if P not in [100, 2000]:
            continue
        train = [
            [
                v
                for (j, u, b), v in z.items()
                if j != r and (t == u) == (mode == "same") and b == s
            ]
            for s in [100, 2000]
        ]
        if not all(train):
            continue
        a, b = [np.median(v, axis=0) for v in train]
        gap = np.abs(z[r, t, P] - a) - np.abs(z[r, t, P] - b)
        scores.append(0.5 + 0.5 * np.sign(gap) * (1 if P == 2000 else -1))
        ties.append(gap == 0)
    return np.sum(scores, axis=0), np.sum(ties, axis=0), len(scores)


def srow(x):
    x = np.asarray(x)
    return [
        x[0],
        *(
            np.quantile(x[1:].astype(float), [0, 0.025, 0.5, 0.975, 1])
            if len(x) > 1
            else [None] * 5
        ),
    ]


def compute(Q, code):
    N = Q.shape[1]
    assert np.all(np.diff(Q.astype(int), axis=2) >= 0)
    q = Q.astype(np.int64)
    variables = {
        "W": q[:, :, 4] - q[:, :, 0],
        "IQR": q[:, :, 3] - q[:, :, 1],
        "median": q[:, :, 2],
    }
    if code in ["full", "equal"]:
        assert np.allclose(variables["W"][:, 0] * 125 / 1024, D.W)
    out = []
    per = []
    for m in ("Toluene", "Anisole"):
        for what, h in variables.items():
            z = {
                (j, t, P): h[v].sum(axis=0) * (mult // len(v))
                for (mol, j, t, P), v in groups.items()
                if mol == m
            }
            order = sorted(set((j, t) for j, t, P in z))
            X = np.array([[z[j, t, P] for P in p] for j, t in order])

            def add(metric, n, y):
                out.append([m, what, metric, n, *srow(y)])

            add("endpoint-decreases", len(X), np.sum(X[:, 0] > X[:, -1], axis=0))
            add(
                "strictly-decreasing",
                len(X),
                np.sum((np.diff(X, axis=1) < 0).all(axis=1), axis=0),
            )
            add(
                "median-change-ns",
                len(X),
                np.median(X[:, -1] - X[:, 0], axis=0) * 125 / (1024 * mult),
            )
            for mode in ["same", "different"]:
                score, tie, n = classify(z, mode)
                add("correct-" + mode, n, score)
                add("ties-" + mode, n, tie)
            for name, ix in [("all", list(range(8))), ("interior", list(range(1, 7)))]:
                pairs = list(combinations(ix, 2))
                A = sum(0.5 + 0.5 * np.sign(X[:, i] - X[:, j]) for i, j in pairs)
                add("ordered-" + name, len(X) * len(pairs), A.sum(0))
                for trial in sorted({r for r, t in order}):
                    sel = np.array([r == trial for r, t in order])
                    add(
                        "trial" + str(trial) + "-" + name,
                        sel.sum() * len(pairs),
                        A[sel].sum(0),
                    )
                for (r, t), row in zip(order, A):
                    per.append([m, r, t, what, name, len(pairs), *srow(row)])
    names1 = ["denominator", "original", "min", "p025", "median", "p975", "max"]
    df = pd.DataFrame(out, columns=["molecule", "feature", "metric", *names1])
    df.to_csv("scores-" + code + ".csv", index=False)
    pd.DataFrame(
        per, columns=["molecule", "trial", "temp", "feature", "group", *names1]
    ).to_csv("sweeps-" + code + ".csv", index=False)
    print(
        df[(df.feature == "W") & (~df.metric.str.startswith("trial"))].to_string(
            index=False
        )
    )


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "full":
        compute(np.array([quant(read(n)[None, :]) for n in names]), "full")
    else:
        a = np.load("bins.npz")["q"]
        assert a.shape == (293, 10001, 5)
        compute(a, "equal")
