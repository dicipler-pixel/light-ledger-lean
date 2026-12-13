"""Independent window test. Use RAW for original scan directory, otherwise use lossless pixel subset."""

import os, csv, json, hashlib, sys
from pathlib import Path
import numpy as np

E = 1239.843 / np.polyval(
    np.polyfit(
        [577, 635, 655, 666, 1035.5, 1119, 1137.5],
        [27.2, 26.31, 25.99, 25.85, 20.7, 19.5, 19.2],
        1,
    ),
    np.arange(1340),
)
time = (81 - np.arange(100)) * 0.66
regions = {
    "near": abs(time) <= 1.5,
    "far": (time >= 20) & (time <= 30),
    "placebo": (time >= 40) & (time <= 50),
}
pixels = np.where(np.any([abs(E - q) <= 0.3 for q in (60, 62.5, 65)], axis=0))[0]
P = "selected.npz"
print(sys.version, np.__version__)
if os.getenv("RAW"):
    import h5py

    print(h5py.__version__)
    obs = []
    bg = []
    for r in sorted(json.load(open("record.json"))["files"], key=lambda q: q["key"]):
        if not r["key"].startswith("transient_"):
            continue
        p = Path(os.environ["RAW"]) / r["key"]
        assert "md5:" + hashlib.md5(p.read_bytes()).hexdigest() == r["checksum"]
        with h5py.File(p) as f:
            obs.append([f["data/res0/" + s][..., pixels] for s in ("on", "off")])
            bg.append([f["data/bg0/" + s][..., pixels] for s in ("on", "off")])
    np.savez_compressed(P, pixels=pixels, obs=obs, bg=bg)
d = np.load(P)
a = d["obs"]
b = d["bg"]
assert (
    np.array_equal(pixels, d["pixels"])
    and a.shape == (9, 2, 100, 2, 10, len(pixels))
    and a.dtype == "uint16"
)
print("dims, min,max", a.shape, a.min(), a.max())
print("delay indices", [np.where(v)[0] for v in regions.values()])
rows = []
raws = []
for q in (62.5, 60, 65):
    for w in (0.15, 0.08, 0.30):
        m = abs(E[pixels] - q) <= w
        print("eV/width", q, w, "pixels", pixels[m])
        vals = {}
        for label, t in regions.items():
            yy = a[:, :, t, :, :, :][..., m].sum(axis=(2, 4, 5), dtype=np.int64)
            bb = b[..., m].sum(axis=(2, 3), dtype=np.int64)[:, :, None] * t.sum()
            for j in range(9):
                for k in range(2):
                    raws.append(
                        [
                            q,
                            w,
                            j,
                            k,
                            label,
                            t.sum(),
                            m.sum(),
                            *yy[j, :, k],
                            *bb[j, :, 0],
                        ]
                    )
            assert (yy > bb).all()
            vals[label] = {
                "raw_on_minus_off": (yy[:, 0] - yy[:, 1]) / (m.sum() * 10 * t.sum()),
                "raw_mOD": 1000 * np.log10(yy[:, 1] / yy[:, 0]),
                "bg_mOD": 1000
                * np.log10((yy[:, 1] - bb[:, 1]) / (yy[:, 0] - bb[:, 0])),
            }
        for label in ["near", "placebo"]:
            for metric, v in vals[label].items():
                dv = v - vals["far"][metric]
                z = dv[:, 0] - dv[:, 1]
                if w == 0.15 or q == 62.5 and metric == "raw_on_minus_off":
                    print(
                        label,
                        metric,
                        "positive",
                        (z > 0).sum(),
                        "negative",
                        (z < 0).sum(),
                        "medians",
                        np.median(dv, 0),
                        np.median(z),
                    )
                for j in range(9):
                    rows.append([q, w, j, label, metric, *dv[j], z[j]])
for p, cols, v in [
    (
        "sums.csv",
        "energy halfwidth scan waveplate_idx window ntime npix on off b_on_scaled b_off_scaled",
        raws,
    ),
    ("contrast.csv", "energy halfwidth scan window metric d0 d45 d0_minus_d45", rows),
]:
    with open(p, "w") as f:
        w = csv.writer(f)
        w.writerow(cols.split())
        w.writerows(v)
