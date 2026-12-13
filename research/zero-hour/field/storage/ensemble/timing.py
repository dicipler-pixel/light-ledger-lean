import hashlib, zipfile, numpy as np, io, json, csv
from pathlib import Path

j = json.load(open("meta.json"))
for f in j["files"]:
    if f["key"].startswith(("Figure3", "DataDescription")):
        assert (
            "md5:" + hashlib.md5(Path(f["key"]).read_bytes()).hexdigest()
            == f["checksum"]
        )
z = zipfile.ZipFile("Figure3.zip")
files = sorted(
    k for k in z.namelist() if k.endswith(".txt") and "FluorescenceData" in k
)
assert len(files) == 5
with open("timing.csv", "w") as g:
    w = csv.writer(g)
    w.writerow(
        [
            "file",
            "Omega_over_Gamma",
            "pre_start_ns",
            "pre_count",
            "post_start_ns",
            "post_count",
            "post_over_pre",
        ]
    )
    for f, rabi in zip(files, [8.24, 2.90, 7.83, 0.94, 6.43]):
        a, b = np.loadtxt(io.BytesIO(z.read(f)), skiprows=1, dtype=int).T
        assert np.array_equal(a, np.arange(4000) * 5000) and b.min() >= 0
        # Shift the 5 May run back by two microseconds as observed in the coarse timing scan. No trigger fit.
        off = 2000 if "05_05_" in f else 0

        def c(start):
            return b[(a >= start * 1000) & (a < (start + 1000) * 1000)].sum()

        for h in [0, -250, 250]:
            pre = 9000 - off + h
            for t in [11000, 12000, 13000, 14000]:
                post = t - off + h
                w.writerow([f, rabi, pre, c(pre), post, c(post), c(post) / c(pre)])
                if not h and t == 11000:
                    print(f, rabi, pre, c(pre), post, c(post), c(post) / c(pre))
A = [k for k in z.namelist() if k.endswith(".npy") and "PopulationData" in k]
print("Averaged images", len(A), "folders", sorted(set(t.split("/")[2] for t in A)))
for k in A:
    a = np.load(io.BytesIO(z.read(k)))
    assert a.shape == (250, 300) and np.all(np.isfinite(a))
