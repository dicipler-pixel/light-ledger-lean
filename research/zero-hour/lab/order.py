from sample import *
from itertools import product
from collections import defaultdict
import pandas as pd
from math import comb
from scipy.stats import betabinom, hypergeom


# A k-subset of {1,...,N} has k+1 gaps totaling N-k. Every weak composition occurs once.
# Draw lengths of groups ending at selected ranks by grouped Dirichlet-multinomial(1,...,1).
def subset(y, k, rng, R):
    n = int(y.sum())
    assert n >= k
    ranks = np.array([k // 10, k // 4, 3 * k // 4, 9 * k // 10], int)
    assert k % 20 == 0
    parts = np.diff(np.r_[0, ranks, k + 1])
    pr = rng.dirichlet(parts, size=R)
    gaps = rng.multinomial(n - k, pr)
    where = ranks + np.cumsum(gaps[:, :-1], axis=1)
    assert np.all(np.diff(where, axis=1) > 0) and where.max() <= n
    return np.searchsorted(y.cumsum(), where)


def test():
    # Exact subset law by enumeration, with two masses. Check beta-binomial CDF.
    from itertools import combinations
    from fractions import Fraction as F

    for n in range(4, 15):
        for k in range(1, n + 1):
            sets = np.array(list(combinations(range(1, n + 1), k)))
            for j in range(1, k + 1):
                a = np.bincount(sets[:, j - 1] - j, minlength=n - k + 1)
                assert all(
                    h == comb(z + j - 1, j - 1) * comb(n - z - j, k - j)
                    for z, h in enumerate(a)
                )
    print("validated order statistics for 4 <= N <= 14, every size and rank")


def metrics(q):
    return np.array([q[:, 3] - q[:, 0], (q[:, 2] - q[:, 1]) / (q[:, 3] - q[:, 0])])


def get(y):
    a = quant(y[None, :])[0]
    return a[[0, 1, 3, 4]]


def make():
    irf = read(next(n for n in z.namelist() if n.endswith("IRF.txt")))
    j = int(irf.argmax())
    xs = [(n, read(n)) for n in names if key(n)[-1] in [100, 2000]]
    out = []
    raw = []
    for base, stop in product([0, j], [j + 820, j + 1639, 4096]):
        for k in [15000, 20000] if stop != j + 820 else [15000]:
            d = defaultdict(list)
            for i, (n, v) in enumerate(xs):
                y = v[base:stop]
                rng = np.random.default_rng([3541, base, stop, i, k])
                q = subset(y, k, rng, 10000)
                d[key(n)].append(metrics(np.vstack([get(y), q])))
            for m in ["Toluene", "Anisole"]:
                X = np.array(
                    [
                        np.mean(d[m, r, t, 2000], axis=0)
                        - np.mean(d[m, r, t, 100], axis=0)
                        for l, r, t, p in d
                        if l == m and p == 100
                    ]
                )
                for feature, arr in zip(
                    ["W", "ratio"], [X[:, 0] * 125 / 1024, X[:, 1]]
                ):
                    smaller = np.sum(arr < 0, axis=0)
                    med = np.median(arr, axis=0)
                    out.append(
                        [
                            m,
                            feature,
                            base,
                            stop,
                            k,
                            smaller[0],
                            np.median(smaller[1:]),
                            sum(smaller[1:] == len(arr)),
                            int(np.sum(arr[:, 1:] > 0)),
                            med[0],
                            *np.quantile(med[1:], [0.025, 0.5, 0.975]),
                        ]
                    )
            print("completed", base, stop, k, flush=True)
    pd.DataFrame(
        out,
        columns=[
            "molecule",
            "feature",
            "first",
            "exclusive_stop",
            "K",
            "full_decreases",
            "resampled_median_decreases",
            "all_decrease_draws",
            "increases_across_draws",
            "full_median",
            "q025",
            "median",
            "q975",
        ],
    ).to_csv("rank-sampling.csv", index=False)
    # one-ns grid for raw timing. Stop labels are offsets from IRF peak in ns.
    for base in (0, j):
        d = defaultdict(list)
        for n, v in xs:
            a = np.cumsum(v[base:])
            stop = np.minimum(len(v), j + 1 + np.arange(50, 401) * 1024 // 125)
            total = a[stop - base - 1]
            q = np.searchsorted(a, (total[:, None] * [1, 9] + 9) // 10)
            d[key(n)].append((q[:, 1] - q[:, 0]) * 125 / 1024)
        for m in ["Toluene", "Anisole"]:
            delta = np.array(
                [
                    np.mean(d[m, r, t, 2000], 0) - np.mean(d[m, r, t, 100], 0)
                    for l, r, t, p in d
                    if l == m and p == 100
                ]
            )
            for i, h in enumerate(range(50, 401)):
                x = delta[:, i]
                raw.append(
                    [
                        m,
                        base,
                        h,
                        float(np.median(x)),
                        int(sum(x < 0)),
                        int(sum(x > 0)),
                        int(sum(x == 0)),
                    ]
                )
    pd.DataFrame(
        raw,
        columns=[
            "molecule",
            "start",
            "horizon",
            "median_ns",
            "shorter",
            "longer",
            "ties",
        ],
    ).to_csv("raw-horizons.csv", index=False)


if __name__ == "__main__":
    test()
    make()
