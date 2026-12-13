"""Exact arithmetic check after the late-control miss."""

import numpy as np, csv, statistics as st
from fractions import Fraction as R
from itertools import product

D = np.load("selected.npz")
Y = D["obs"].astype(np.int64)
P = D["pixels"]
F = list(csv.DictReader(open("contrast.csv")))
out = []
for frame_min, frame_max, name in [
    (1091, 1097, "62.5"),
    (1032, 1039, "60"),
    (1146, 1151, "65"),
]:
    idx = [list(P).index(k) for k in range(frame_min, frame_max + 1)]
    x = sum(Y[..., i].sum(axis=-1) for i in idx)
    a, b, c = [range(79, 84), range(36, 51), range(6, 21)]

    def mean(j, k, q, t):
        return R(sum(int(x[j, q, l, k]) for l in t), len(t) * 10 * len(idx))

    def effect(j, k, subset=a, baseline=b, states=(0, 1)):
        return sum(
            (-1) ** q * (mean(j, k, q, subset) - mean(j, k, q, baseline))
            for q in states
        )

    pairs = list(product(range(9), range(2)))
    obs = {p: effect(*p) for p in pairs}
    rows = [
        r
        for r in F
        if r["metric"] == "raw_on_minus_off"
        and r["window"] == "near"
        and float(r["energy"]) == float(name)
        and float(r["halfwidth"]) == 0.15
    ]
    for j, k in pairs:
        assert abs(float(obs[j, k]) - float(rows[j]["d45" if k else "d0"])) < 1e-9
    for version, sel, base, states in [
        ("on–off", a, b, (0, 1)),
        ("on–off placebo reference", a, c, (0, 1)),
        ("on only", a, b, (0,)),
        ("off only negated", a, b, (1,)),
        ("placebo", c, b, (0, 1)),
    ]:
        features = {(j, k): effect(j, k, sel, base, states) for j, k in pairs}
        diff = [features[j, 0] - features[j, 1] for j in range(9)]
        score = 0
        for j, k in pairs:
            m = [st.median(features[l, i] for l in range(9) if l != j) for i in (0, 1)]
            gap = abs(m[1 - k] - features[j, k]) - abs(m[k] - features[j, k])
            score += 1 if gap > 0 else 0.5 if gap == 0 else 0
        print(
            name,
            version,
            "median",
            round(float(st.median(diff)), 4),
            "neg",
            sum(u < 0 for u in diff),
            "prediction score",
            score,
            "/18",
        )
        out.append([name, version, score, *map(float, diff)])
    with open("slide" + name + ".csv", "w") as f:
        writer = csv.writer(f)
        writer.writerow(["frame", "delay_fs", "median", *[str(i) for i in range(9)]])
        for r in range(2, 98):
            t = range(r - 2, r + 3)
            diff = [effect(j, 0, t) - effect(j, 1, t) for j in range(9)]
            writer.writerow(
                [
                    r,
                    round((81 - r) * 0.66, 2),
                    float(st.median(diff)),
                    *map(float, diff),
                ]
            )
with open("checks.csv", "w") as f:
    writer = csv.writer(f)
    writer.writerow(
        ["energy", "method", "prediction_score", *[str(i) for i in range(9)]]
    )
    writer.writerows(out)
