import csv, zipfile, io
from pathlib import Path

p = Path(__file__).resolve().parent
Z = zipfile.ZipFile(p.parent / "color/dataset.zip")
n = 0
for a in ("minus", "plus"):
    (f,) = [
        s for s in Z.namelist() if "_" + a + "_" in s and s.endswith("Basis_HH.csv")
    ]
    U = list(csv.DictReader(io.StringIO(Z.read(f).decode())))
    for sign, col, *counts in csv.reader(open(p / "hh.tsv"), delimiter="\t"):
        if sign != a:
            continue
        u = [int(float(x[col])) for x in U]
        tgt = [int(y.replace(",", "")) for y in counts]
        obs = [sum(u), u[49], u[0], u[98]]
        if obs != tgt:
            print(a, col, obs, tgt)
        n += sum(x == y for x, y in zip(obs, tgt))
print(n, "of 80 verified")
assert n == 80
