import sympy as s, csv, hashlib
from pathlib import Path
import numpy as np

targets = ["17cca777db64b17170f06f67ce9d3ab7", "6140e032f9326d88c5a0959b29b4d8f3"]
ob = []
for p, h in zip(["CIE.csv", "CIE10.csv"], targets):
    assert hashlib.md5(Path(p).read_bytes()).hexdigest() == h
    ob.append(
        {
            int(row[0]): [s.Rational(x) for x in row[1:]]
            for row in csv.reader(open(p))
            if row and int(row[0]) <= 559
        }
    )
wl = list(range(410, 551, 7))
assert len(wl) == 21


def observe(d, obs):
    return s.Matrix(
        [
            [sum(obs[n + d + j][i] for j in range(-2, 3)) / 5 for n in wl]
            for i in range(3)
        ]
    )


M = s.Matrix.vstack(
    s.ones(1, len(wl)), s.Matrix([wl]), *[observe(d, o) for o in ob for d in [-1, 0, 1]]
)
print(M.shape, M.to_DM().rank(), flush=True)
v = M.to_DM().nullspace().to_Matrix().T
assert v.shape == (21, 1)
if v[0] < 0:
    v = -v
a = v.applyfunc(lambda x: max(x, 0))
a = a / sum(a)
b = (-v).applyfunc(lambda x: max(x, 0))
b = b / sum(b)
assert a.dot(b) == 0 and M * a == M * b and sum(a) == sum(b) == 1
print(
    "supports",
    sum(bool(x) for x in a),
    sum(bool(x) for x in b),
    "shared weighted wavelength",
    float((M * a)[1]),
)
print(
    "largest singular / smallest nonzero singular value of original matrix including wavelengths",
    np.linalg.cond(np.array(M, dtype=float)),
)
for d in [-3, -2, -1, 0, 1, 2, 3]:
    print(d, [float(max(abs(x) for x in observe(d, o) * (a - b))) for o in ob])
with open("bands.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(["nm_center", "earlyA", "lateA", "exact_spectrum1", "exact_spectrum2"])
    for k, i in enumerate(wl):
        w.writerow([i, float(a[k] / 2), float(b[k] / 2), a[k], b[k]])
print("one gate band maxima", float(max(a)), float(max(b)))
print("minimum nonzero band weight", float(min(x for x in list(a) + list(b) if x)))
