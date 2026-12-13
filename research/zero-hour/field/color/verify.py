"""Cross-check both parsers and the equal-degree argument with small exact enumeration."""

from itertools import product
import csv

lookup = {
    (r["basis"], r["state"], int(r["i"])): r
    for r in csv.DictReader(open("balanced.csv"))
}
seen = set()
for r in csv.DictReader(open("contrasts.csv")):
    if r["test"] != "plus_minus":
        continue
    for side, s in [("a", "plus"), ("b", "minus")]:
        key = (r["basis"], s, int(r["i"]))
        record = lookup[key]

        def y(name):
            return int(r[side + "_" + name])

        for q, pair in [
            ("same", ["T1_R1", "T2_R2"]),
            ("TT_RR", ["T1_T2", "R1_R2"]),
            ("TR_RT", ["T1_R2", "R1_T2"]),
        ]:
            assert int(record["cap_" + q]) == min(map(y, pair))
        seen.add(key)
assert len(seen) == 1188
print("1188 records, two parsers agree on all 3564 opposite edge capacities")
for edges in product(range(3), repeat=6):
    caps = [min(edges[i : i + 2]) for i in (0, 2, 4)]
    solutions = {}
    for a, b, c, d, e, f in product(*(range(q + 1) for q in edges)):
        if a + c + e == a + d + f == b + c + f == b + d + e:
            assert a == b and c == d and e == f
            solutions.setdefault(a + c + e, set()).add(c + e)
    assert solutions == {
        k: set(range(max(0, k - caps[0]), min(k, caps[1] + caps[2]) + 1))
        for k in range(sum(caps) + 1)
    }
print("all 729 six-edge tables over 0,1,2, all subtable degrees and cross ranges agree")
