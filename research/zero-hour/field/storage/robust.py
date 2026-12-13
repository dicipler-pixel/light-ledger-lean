from peaks import *


def robust(y, en, k):
    s = np.median(np.lib.stride_tricks.sliding_window_view(y, k), axis=1)
    i = np.where(s == s.max())[0]
    return en[i[(len(i) - 1) // 2] + k // 2]


def main():
    with open("robust.csv", "w") as g:
        w = csv.writer(g)
        w.writerow(["file", "frame", "M3_meV", "M9_meV", "M15_meV", "M31_meV"])
        for f in sorted(z.namelist()):
            if not f.startswith(
                ("Fig2/Fig2a/", "Fig2/Fig2d/", "Fig3/")
            ) or not f.endswith(".spe"):
                continue
            x, en, ex = parse(f)
            for i, y in enumerate([np.median(x, 0), *x]):
                vals = [robust(y, en, k) for k in (3, 9, 15, 31)]
                w.writerow([f, "median" if not i else i, *vals])
                if not i or "Fig2a" in f and "3ML" not in f:
                    print(f[-16:], i, np.round(vals, 2))


if __name__ == "__main__":
    main()
