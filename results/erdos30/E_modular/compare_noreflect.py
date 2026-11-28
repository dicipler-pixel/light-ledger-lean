#!/usr/bin/env python3
"""Compare the validation run without reflection to rows 48..100 of the main run."""
import csv
from pathlib import Path

old = list(csv.DictReader(Path("modular_1_100.csv").open()))[47:]
new = list(csv.DictReader(Path("modular_noreflect_48_100.csv").open()))
assert len(old) == len(new) == 53
for a, b in zip(old, new):
    assert a["v"] == b["v"]
    assert a["difference_bound"] == b["difference_bound"], a["v"]
    assert a["max_size"] == b["max_size"], a["v"]
    old_targets = [x.split(":")[0] for x in a["failed_target_nodes"].split(";") if x]
    new_targets = [x.split(":")[0] for x in b["failed_target_nodes"].split(";") if x]
    assert old_targets == new_targets, a["v"]
    assert int(a["max_size"]) == len(b["witness"].split())
print("PASS: no-reflection search reproduces all maxima and failed target levels for v=48..100")
print("No-reflection total nodes:", sum(int(r["total_nodes"]) for r in new))
print("Original total nodes on same rows:", sum(int(r["total_nodes"]) for r in old))
