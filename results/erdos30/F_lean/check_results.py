#!/usr/bin/env python3
"""Exact consistency checks; maximality itself is proved by the Lean search."""
import ast
import csv
import itertools
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent
with (root / "results" / "h_0_18.csv").open(newline="") as f:
    rows = list(csv.DictReader(f))

for row in rows:
    n, claimed = int(row["N"]), int(row["h"])
    text = row["representative"]
    a = [] if text == "[]" else [int(x) for x in re.findall(r"\d+", text)]
    assert len(a) == len(set(a)) == claimed, (n, a, claimed)
    assert all(1 <= x <= n for x in a), (n, a)
    differences = [y - x for x, y in itertools.permutations(a, 2)]
    assert len(differences) == len(set(differences)), (n, a)

bench = (root / "results" / "bench-0-18.log").read_text()
match = re.search(r"\[\(0, 0\).*?\)\]", bench, re.DOTALL)
assert match, "Lean sequence not found in bench log"
lean_values = dict(ast.literal_eval(match.group(0)))
csv_values = {int(row["N"]): int(row["h"]) for row in rows}
assert lean_values == csv_values == dict(zip(range(19), [0, 1, 2, 2, 3, 3, 3,
    4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 6]))
print("PASS: 19 exact values agree with the Lean bench log and literal expected sequence")
print("PASS: every representative has the claimed size, bounds, and unique nonzero differences")
