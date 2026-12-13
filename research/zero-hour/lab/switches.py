"""Counterfactual records in the observed margins. Only X is an observation."""

import numpy as np, csv, itertools, math
from pathlib import Path

a = np.loadtxt("search/7938744_fig1c.dat")
w = a[:, 0]
X = a[:, 1:].astype(np.int64)
assert np.array_equal(X, a[:, 1:]) and X.min() >= 0 and np.all(np.diff(w) > 0)
n, m = X.shape
sel = np.searchsorted(w, 436.30)
assert sel == 40
L = X.cumsum(axis=0)
i, j = np.triu_indices(m, k=1)
i, j = i[L[-1, i] == L[-1, j]], j[L[-1, i] == L[-1, j]]
Q = L[:-1, i] == L[:-1, j]
assert len(i) == 146 and Q[sel - 1].sum() == 3
assert not np.any(np.arange(n) @ (X[:, i] - X[:, j]) == 0)
with open("thresholds.csv", "w") as f:
    z = csv.writer(f)
    z.writerow(
        [
            "n_short",
            "last_short_nm",
            "first_long_nm",
            "matches_among_146",
            "additional_matches_with_original_cut",
        ]
    )
    for t, mask in enumerate(Q, 1):
        z.writerow([t, w[t - 1], w[t], mask.sum(), (mask & Q[sel - 1]).sum()])
print(
    "77 cuts: min/median/max matches, cuts with zero",
    Q.sum(1).min(),
    np.median(Q.sum(1)),
    Q.sum(1).max(),
    sum(Q.sum(1) == 0),
)
print(
    "cuts 39..41",
    Q.sum(1)[38:41],
    "cuts resolving all three when added",
    sum(~Q[:, Q[sel - 1]].any(1)),
)


# Keep bin sums, both band sums for every frame and optional integer index moments.
def check(Y, deg):
    assert Y.min() >= 0 and np.array_equal(Y.sum(1), X.sum(1))
    for r in [slice(0, sel), slice(sel, n)]:
        for k in range(deg + 1):
            v = np.arange(n)[r] ** k
            assert np.array_equal(v @ Y[r], v @ X[r])


for deg in range(4):
    d = deg + 2
    counts = []
    Y = X.copy()
    Z = X.copy()
    c = np.array([(-1) ** k * math.comb(d - 1, k) for k in range(d)], dtype=np.int64)
    assert [np.arange(d) ** j @ c for j in range(deg + 1)] == [0] * (deg + 1)
    assert np.arange(d) ** (deg + 1) @ c != 0
    for left, right in [(0, sel), (sel, n)]:
        for r in range(left, right - d + 1, d):
            for t in range(0, m - 1, 2):
                A = X[r : r + d, t : t + 2]
                step = np.column_stack([c, -c])
                hi = int(np.min(A[step < 0] // -step[step < 0]))
                lo = -int(np.min(A[step > 0] // step[step > 0]))
                counts.append(hi - lo + 1)
                Y[r : r + d, t : t + 2] += hi * step
                Z[r : r + d, t : t + 2] += lo * step
                assert (
                    np.min(A + (hi + 1) * step) < 0 and np.min(A + (lo - 1) * step) < 0
                )
    check(Y, deg)
    check(Z, deg)
    assert not np.array_equal(Y, Z)
    count = math.prod(counts)
    print(
        "degree",
        deg,
        "blocks",
        len(counts),
        "nontrivial",
        sum(q >= 2 for q in counts),
        "guaranteed binary exponent",
        count.bit_length() - 1,
        "decimal digits",
        len(str(count)) if count.bit_length() < 14000 else int(math.log10(count)) + 1,
        "changed cells upper witness",
        np.sum(X != Y),
    )
    if deg == 1:
        np.savetxt(
            "counterfactual-only.csv",
            Y,
            fmt="%d",
            delimiter=",",
            header="Synthetic 78 by 150 alternative, same row order and frame order as fig1c.dat. EXCLUDES wavelength column.",
        )
        z = np.loadtxt("counterfactual-only.csv", delimiter=",", dtype=int)
        check(z, 1)
        print(
            "index moment preserved, largest wavelength mean difference pm",
            np.max(abs(1000 * (w @ (Y - X)) / X.sum(0))),
        )
