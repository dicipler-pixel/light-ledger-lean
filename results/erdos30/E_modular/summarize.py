#!/usr/bin/env python3
"""Generate exact integer-only summary.json from the certified CSV."""
import csv
import json
from pathlib import Path

rows = list(csv.DictReader(Path("modular_1_100.csv").open()))
by_v = {int(r["v"]): r for r in rows}
exceptions = [int(r["v"]) for r in rows if r["failed_target_nodes"]]
assert all(int(by_v[v]["max_size"]) == int(by_v[v]["difference_bound"]) - 1 for v in exceptions)
assert all(int(r["max_size"]) == int(r["difference_bound"])
           for r in rows if int(r["v"]) not in exceptions)


def prime_power_factor(q):
    """Return (p,e) exactly when q=p**e with p prime and e>=1; else None."""
    if q < 2:
        return None
    n, factors = q, []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            factors.append((d, e))
        d += 1
    if n > 1:
        factors.append((n, 1))
    if len(factors) != 1:
        return None
    p, e = factors[0]
    assert p ** e == q
    return p, e


constructions = []
for q in range(2, 10):
    pp = prime_power_factor(q)
    if pp is None:
        continue
    for name, v, size in (("Singer", q*q + q + 1, q+1),
                          ("Bose-Chowla", q*q - 1, q)):
        if v > 100:
            continue
        r = by_v[v]
        assert int(r["difference_bound"]) == size == int(r["max_size"])
        constructions.append({"q": q, "q_factorization": f"{pp[0]}^{pp[1]}",
                              "construction": name, "v": v, "size": size,
                              "computed_cyclic_maximum": int(r["max_size"]),
                              "witness_found_by_search": list(map(int, r["witness"].split()))})

summary = {
    "range": [1, 100],
    "definition": "nonempty A subset Z_v with every nonzero residue having at most one ordered representation a-b, a,b in A",
    "elementary_bound": "b(v)=max{k>=1:k(k-1)<=v-1}",
    "maximum_formula": "m(v)=b(v), except m(v)=b(v)-1 at exceptional_v",
    "exceptional_v": exceptions,
    "exception_count": len(exceptions),
    "construction_comparisons": constructions,
    "total_search_nodes_including_successful_witness_searches": sum(int(r["total_nodes"]) for r in rows),
    "total_nodes_in_failed_larger_target_searches": sum(
        sum(int(item.split(":")[1]) for item in r["failed_target_nodes"].split(";") if item)
        for r in rows),
    "sum_of_per_modulus_elapsed_microseconds_display_only": sum(int(r["elapsed_us"]) for r in rows),
    "largest_failed_search_by_nodes": max(
        ({"v": int(r["v"]), "target": int(item.split(":")[0]), "nodes": int(item.split(":")[1])}
         for r in rows for item in r["failed_target_nodes"].split(";") if item),
        key=lambda x: x["nodes"]),
    "one_way_interval_lift": "adding 1 to each witness proves h(v)>=m(v), but proves no interval maximality",
    "not_established": ["no exact interval h(N) value or interval maximality", "no cyclic result beyond v=100",
                         "no new proof of Singer or Bose-Chowla existence theorems"]
}
Path("summary.json").write_text(json.dumps(summary, indent=2) + "\n")
print("Wrote summary.json")
print("Exceptions:", exceptions)
print("Construction comparisons:", len(constructions))
