"""Exploratory Fourier contrast check. Separate captures, NO witness reconstruction."""

import csv, hashlib, sys, openpyxl as op, numpy as np
from pathlib import Path

print("Python", sys.version, "numpy", np.__version__, "openpyxl", op.__version__)


def read(i):
    p = Path(f"41567_2026_3506_MOESM{i}_ESM.xlsx")
    print(p, hashlib.sha256(p.read_bytes()).hexdigest())
    b = op.load_workbook(p, read_only=True, data_only=True)
    return {
        a.title: np.array(list(a.values))
        for a in b
        if a.max_row == 256 and not a.title.startswith("Fig4c")
    }


d = {**read(2), **read(4)}
for k, v in d.items():
    assert v.dtype.kind in "iu" and v.shape == (256, 256)
    print(k, v.sum(), int((v < 0).sum()), v.min(), v.max())
X, Y = np.indices((256, 256))
r = (X + 128) % 256 - 128
c = (Y + 128) % 256 - 128


def F(v, mask):
    a = v * mask
    return np.fft.fft2(a) / a.sum()


with open("contrast.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        "channel low high train offset k_row k_col same mixed same_peak_all mixed_peak_all".split()
    )
    for ch, u, v in [("Position", "a", "c"), ("Momentum", "b", "d")]:

        def corrected(k):
            z = "Ext. Fig. 2" + k
            return d[z] - d[z + " fc"]

        ref = corrected(u)
        mixed = corrected(v)
        same = d["Fig4b " + ch]
        for lo, hi in [(1, 128), (3, 80), (6, 80), (10, 80)]:
            valid = (
                (r * r + c * c >= lo * lo)
                & (r * r + c * c < hi * hi)
                & ((r > 0) | ((r == 0) & (c > 0)))
            )
            for cut in ["all", "row", "col", "checker"]:
                m = {
                    "all": np.ones_like(X),
                    "row": X % 2,
                    "col": Y % 2,
                    "checker": (X + Y) % 2,
                }[cut]
                for t in [1] if cut == "all" else [1, 0]:
                    train = m == t
                    test = ~train if cut != "all" else train

                    def diff(z, mask):
                        return abs(F(z, mask) - F(ref, mask)) * valid

                    a = diff(same, train)
                    idx = np.unravel_index(a.argmax(), a.shape)
                    b, g = diff(same, test), diff(mixed, test)
                    row = [
                        ch,
                        lo,
                        hi,
                        cut,
                        t,
                        r[idx],
                        c[idx],
                        b[idx],
                        g[idx],
                        b.max(),
                        g.max(),
                    ]
                    w.writerow(row)
                    if cut == "all" or lo == 6:
                        print(
                            *[
                                round(float(t), 4) if isinstance(t, np.floating) else t
                                for t in row
                            ]
                        )
