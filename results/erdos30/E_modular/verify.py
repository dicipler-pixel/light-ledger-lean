#!/usr/bin/env python3
"""Independent exact checks for modular_1_100.csv. Integers only."""
import argparse
import csv
import itertools
import math
from pathlib import Path


def difference_sidon(a, v):
    differences = [(x - y) % v for x in a for y in a if x != y]
    return 0 not in differences and len(differences) == len(set(differences))


def sum_sidon(a, v):
    sums = [(a[i] + a[j]) % v for i in range(len(a)) for j in range(i, len(a))]
    return len(sums) == len(set(sums))


def exact_brute_max(v):
    """No translation/reflection symmetry and no branch-and-bound."""
    best = []
    # All subsets, including empty, also independently test the two definitions.
    for mask in range(1 << v):
        a = [x for x in range(v) if (mask >> x) & 1]
        assert difference_sidon(a, v) == sum_sidon(a, v), (v, a)
        if difference_sidon(a, v) and len(a) > len(best):
            best = a
    return best


def exact_brute_decision(v, target, contains_zero=True):
    """Complete combination enumeration for a specified size; no tree pruning."""
    pool = range(1, v) if contains_zero else range(v)
    extra = target - 1 if contains_zero else target
    for rest in itertools.combinations(pool, extra):
        a = (0,) + rest if contains_zero else rest
        if difference_sidon(a, v):
            assert sum_sidon(a, v)
            return a
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path)
    parser.add_argument("--powerset-max", type=int, default=16)
    parser.add_argument("--decision-max", type=int, default=34)
    args = parser.parse_args()
    rows = list(csv.DictReader(args.csv.open()))
    checked_witnesses = 0
    failures = []
    for r in rows:
        v = int(r["v"])
        bound = int(r["difference_bound"])
        size = int(r["max_size"])
        a = tuple(map(int, r["witness"].split()))
        assert 1 <= bound
        # Recompute the necessary cardinality bound without square roots.
        exact_bound = 1
        while (exact_bound + 1) * exact_bound <= v - 1:
            exact_bound += 1
        assert bound == exact_bound
        assert bound * (bound - 1) <= v - 1 < (bound + 1) * bound
        assert len(a) == size and len(set(a)) == size
        assert all(0 <= x < v for x in a)
        assert 1 <= size <= bound
        assert difference_sidon(a, v), (v, a)
        assert sum_sidon(a, v), (v, a)
        checked_witnesses += 1
        fs = r["failed_target_nodes"]
        parsed = [] if not fs else [tuple(map(int, item.split(":"))) for item in fs.split(";")]
        assert [t for t, nodes in parsed] == list(range(bound, size, -1))
        assert all(nodes > 0 for t, nodes in parsed)
        assert int(r["total_nodes"]) > sum(nodes for t, nodes in parsed)
        if parsed:
            failures.append((v, bound, parsed))
        if v <= args.powerset_max:
            independent = exact_brute_max(v)
            assert len(independent) == size, (v, independent, a)
        if v <= args.decision_max:
            for target, nodes in parsed:
                witness = exact_brute_decision(v, target)
                assert witness is None, (v, target, witness)
            # Also independently reproduce the successful size decision.
            witness = exact_brute_decision(v, size)
            assert witness is not None and len(witness) == size
    print(f"PASS: {len(rows)} rows; {checked_witnesses} witnesses pass both modular definitions")
    print(f"PASS: full powerset maxima and definition equivalence for v <= {args.powerset_max}")
    print(f"PASS: unpruned fixed-cardinality decisions for every v <= {args.decision_max}")
    print(f"Rows with exhaustive larger-target exclusions: {len(failures)}")
    print("Largest independently unpruned excluded decision:",
          max(((v, t) for v, bound, ps in failures for t, n in ps if v <= args.decision_max),
              default=None))


if __name__ == "__main__":
    main()
