import csv, hashlib, sympy as s
from pathlib import Path

assert (
    hashlib.md5(Path("CIE.csv").read_bytes()).hexdigest()
    == "17cca777db64b17170f06f67ce9d3ab7"
)
observer = {
    int(n): [s.Rational(x) for x in xyz] for n, *xyz in csv.reader(open("CIE.csv"))
}
wl = [410, 450, 490, 530, 580, 650]
M = s.Matrix([[1, n, *observer[n]] for n in wl]).T
[v] = M.nullspace()
assert M.rank() == 5 and all(x for x in v)
if v[0] < 0:
    v = -v
u = v.applyfunc(lambda t: max(t, 0))
u = u / sum(u)
w = (-v).applyfunc(lambda t: max(t, 0))
w = w / sum(w)
assert M * u == M * w and u.dot(w) == 0
# Two histories. Divide each gate by 2 to give unit total energy.
A = u.row_join(w) / 2
B = w.row_join(u) / 2
assert M * A == M * B and A * s.ones(2, 1) == B * s.ones(2, 1) and A != B
print("rank", M.rank(), "nullity", len(M.nullspace()))
print("per unit energy", list(M * u.evalf(14)))
for a in [u, w]:
    print(list(a), [float(r) for r in a])
print("first three energy difference", sum(u[:3]) - sum(w[:3]))
with open("color-books.csv", "w") as f:
    z = csv.writer(f)
    z.writerow(
        [
            "nm",
            "A_early",
            "A_late",
            "B_early",
            "B_late",
            "A_early_exact",
            "A_late_exact",
            "B_early_exact",
            "B_late_exact",
        ]
    )
    for i, n in enumerate(wl):
        r = list(A.row(i)) + list(B.row(i))
        z.writerow([n, *map(float, r), *r])
for d in [-2, -1, 1, 2]:
    P = s.Matrix([observer[n + d] for n in wl]).T
    print(
        "shift_nm",
        d,
        "max absolute XYZ difference,unit energy",
        float(max(abs(a) for a in P * (u - w))),
    )
