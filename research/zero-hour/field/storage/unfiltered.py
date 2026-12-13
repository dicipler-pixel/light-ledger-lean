from peaks import *

# Retrospective windows selected from group spectra, never a blind prediction.
with open("windows.csv", "w") as g:
    w = csv.writer(g)
    w.writerow(
        [
            "arm",
            "frame",
            "width_meV",
            "n_low",
            "n_high",
            "mean_low",
            "mean_high",
            "mean_difference",
        ]
    )
    for width in (5, 10, 15, 20):
        for arm in ("Ag", "2ML_NaCl", "3ML_NaCl", "background"):
            y, e, t = parse("Fig2/Fig2a/Fig2a_" + arm + ".spe")
            a, b = [y[:, np.abs(e - m) < width / 2] for m in (1327, 1348)]
            d = a.mean(1) - b.mean(1)
            print(width, arm, a.shape[1], b.shape[1], np.round(d, 2))
            for i, (x, zval) in enumerate(zip(a, b), 1):
                w.writerow(
                    [
                        arm,
                        i,
                        width,
                        len(x),
                        len(zval),
                        x.mean(),
                        zval.mean(),
                        x.mean() - zval.mean(),
                    ]
                )
