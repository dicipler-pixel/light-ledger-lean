from itertools import combinations
import numpy as np, csv, collections

X = np.loadtxt("search/7938744_fig1c.dat")
w = X[:, 0]
x = X[:, 1:].astype(int)
long = x[w >= 436.30, :].sum(0)
total = x.sum(0)
seen = collections.defaultdict(list)
for j, s in enumerate(total):
    seen[int(s)].append(j)
pairs = [(i, j) for v in seen.values() for i, j in combinations(v, 2)]
match = [(i, j) for i, j in pairs if long[i] == long[j]]
print(
    len(seen),
    "distinct sums;",
    len(pairs),
    "pairs with matching total;",
    len(match),
    "also with same long-channel sum",
)
with open("frame-pairs.csv", "w") as f:
    z = csv.writer(f)
    z.writerow(
        [
            "first_frame_0based",
            "second_frame_0based",
            "total",
            "first_long",
            "second_long",
            "absolute_half_L1",
            "signed_centroid_change_pm",
        ]
    )
    for i, j in sorted(pairs):
        z.writerow(
            [
                i,
                j,
                total[i],
                long[i],
                long[j],
                abs(x[:, i] - x[:, j]).sum() / 2,
                1000 * (w @ (x[:, j] - x[:, i])) / total[i],
            ]
        )
for i, j in (match if match else sorted(pairs))[:3]:
    print(i, j, total[i], long[i], long[j], "different bins", sum(x[:, i] != x[:, j]))
# Fully matched readings of the moments of bin index from different frames are a separate question.
print(
    "exact first bin-index moment matches among equal totals",
    sum(int(np.arange(len(w)) @ (x[:, i] - x[:, j]) == 0) for i, j in pairs),
)
