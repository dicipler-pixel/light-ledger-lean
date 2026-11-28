#!/usr/bin/env python3
"""Exact, independent checks for algebraic-cut Sidon stress witnesses.

Run from .ultramath/smx0ois0n/m6 with no arguments. The checker reads the
project's construction records but imports none of their generation code.
It does not recheck the exhaustive affine minimisation claims; it checks each
selected witness, its displayed affine gap, and the modular pair-count
identities proved in report.md. No floating-point operation is used.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def normalized_one_based(marks: list[int], n: int) -> list[int]:
    assert marks and min(marks) == 1 and max(marks) == n
    a = [x - 1 for x in marks]
    assert len(set(a)) == len(a) and min(a) == 0 and max(a) == n - 1
    return sorted(a)


def cut_metrics(a: list[int], n: int, v: int) -> dict[str, int]:
    """Check integer and wrapped differences and return exact invariants."""
    k = len(a)
    assert 0 < n <= v
    forward = [y - x for i, x in enumerate(a) for y in a[i + 1 :]]
    assert len(forward) == k * (k - 1) // 2
    assert len(set(forward)) == len(forward), "integer Sidon failure"
    assert all(1 <= d < n for d in forward)
    r = Counter(forward)
    wrapped = Counter((x - y) % n for x in a for y in a if x != y)
    assert sum(wrapped.values()) == k * (k - 1)
    assert wrapped.get(0, 0) == 0
    for d in range(1, n):
        assert wrapped[d] == r[d] + r[n - d]
        assert 0 <= wrapped[d] <= 2
    c = sum(wrapped[d] == 2 for d in range(1, n))
    z = sum(wrapped[d] == 0 for d in range(1, n))
    assert sum(wrapped[d] for d in range(1, n)) == k * (k - 1)
    assert c - z == k * (k - 1) - (n - 1)
    assert c + z <= n - 1
    assert sum(wrapped[d] ** 2 for d in range(1, n)) == k * (k - 1) + 2 * c
    return {
        "k": k,
        "N": n,
        "v": v,
        "gap": v - n,
        "forward_differences": len(forward),
        "C": c,
        "Z": z,
        "wrapped_energy": k * (k - 1) + 2 * c,
    }


def check_modular_set(original: list[int], v: int, singer: bool) -> None:
    k = len(original)
    assert len(set(original)) == k and all(0 <= x < v for x in original)
    differences = [(x - y) % v for x in original for y in original if x != y]
    assert len(set(differences)) == len(differences) == k * (k - 1)
    if singer:
        assert set(differences) == set(range(1, v))
    sums = [(x + y) % v for i, x in enumerate(original) for y in original[i:]]
    assert len(set(sums)) == len(sums) == k * (k + 1) // 2


def displayed_gap(residues: list[int], v: int) -> int:
    """Return the largest cyclic edge distance and the resulting empty gap."""
    b = sorted(residues)
    distances = [(b[(i + 1) % len(b)] - b[i]) % v for i in range(len(b))]
    assert sum(distances) == v and min(distances) >= 1
    edge = max(distances)
    n = v - edge + 1
    return edge, v - n


def check_singer_bose(path: Path) -> list[dict[str, int | str]]:
    rows = json.loads(path.read_text())
    assert len(rows) == 140
    output: list[dict[str, int | str]] = []
    for row in rows:
        family = "Singer" if row["construction"].startswith("Singer") else "Bose-Chowla"
        q, v, k, n = (row[x] for x in ("q", "period", "size", "N"))
        if family == "Singer":
            assert v == q * q + q + 1 and k == q + 1 and v - k * k == -q
        else:
            assert v == q * q - 1 and k == q and v - k * k == -1
        check_modular_set(row["original_D"], v, family == "Singer")
        edge, empty_gap = displayed_gap(row["best_residues"], v)
        assert n == v - edge + 1 and empty_gap == v - n
        metrics = cut_metrics(normalized_one_based(row["witness"], n), n, v)
        metrics.update({"family": family, "parameter": q, "unit": row["best_unit"]})
        output.append(metrics)
    return output


def ruzsa_residues(p: int, primitive_root: int) -> list[int]:
    k, v = p - 1, p * (p - 1)
    residues = []
    for i in range(1, k + 1):
        target = pow(primitive_root, i, p)
        candidates = [x for x in range(i, i + k * p, k) if x < v and x % p == target]
        assert len(candidates) == 1
        residues.append(candidates[0] % v)
    assert len(set(residues)) == k
    return residues


def check_ruzsa(path: Path) -> list[dict[str, int | str]]:
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 94
    output: list[dict[str, int | str]] = []
    for row in rows:
        p = int(row["p"])
        k, v, n = int(row["k"]), int(row["v"]), int(row["N"])
        primitive_root, unit = int(row["g"]), int(row["u"])
        assert k == p - 1 and v == p * k and v - k * k == k
        original = ruzsa_residues(p, primitive_root)
        check_modular_set(original, v, False)
        dilated = [unit * x % v for x in original]
        edge, empty_gap = displayed_gap(dilated, v)
        assert n == v - edge + 1 and empty_gap == v - n
        marks = [int(x) for x in row["marks"].split()]
        a = normalized_one_based(marks, n)
        b = sorted(dilated)
        possible_cuts = set()
        for i, x in enumerate(b):
            j = (i + 1) % k
            if (b[j] - x) % v == edge:
                start = b[j]
                possible_cuts.add(tuple(1 + (y - start) % v for y in b[j:] + b[:j]))
        assert tuple(marks) in possible_cuts
        metrics = cut_metrics(a, n, v)
        metrics.update({"family": "Ruzsa", "parameter": p, "unit": unit})
        output.append(metrics)
    return output


def exhaustive_small(max_n: int = 10) -> int:
    """Independently exhaust every Sidon subset of every small ambient interval."""
    checked = 0
    for n in range(1, max_n + 1):
        for mask in range(1 << n):
            a = [x for x in range(n) if mask >> x & 1]
            forward = [y - x for i, x in enumerate(a) for y in a[i + 1 :]]
            if len(set(forward)) == len(forward):
                cut_metrics(a, n, n)
                checked += 1
    return checked


def main() -> None:
    parser = argparse.ArgumentParser()
    root = Path(__file__).resolve().parent
    parser.add_argument(
        "--constructions",
        type=Path,
        default=root / "../../../results/erdos30/D_constructions/constructions256.json",
    )
    parser.add_argument(
        "--ruzsa",
        type=Path,
        default=root / "../../../results/erdos30/D_constructions/ruzsa/results/ruzsa_all_p499.csv",
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = check_singer_bose(args.constructions) + check_ruzsa(args.ruzsa)
    small_checked = exhaustive_small()
    summary = {
        "status": "all exact checks passed",
        "floating_point_operations": 0,
        "rows": len(rows),
        "small_ambient_intervals_exhausted_through": 10,
        "small_Sidon_subsets_checked": small_checked,
        "families": {
            family: sum(row["family"] == family for row in rows)
            for family in ("Singer", "Bose-Chowla", "Ruzsa")
        },
        "integer_forward_differences_checked": sum(
            int(row["forward_differences"]) for row in rows
        ),
        "scope": (
            "Selected witnesses and displayed affine gaps only; exhaustive global "
            "affine minimisation was not rerun."
        ),
        "records": rows,
    }
    encoded = json.dumps(summary, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(encoded)
    else:
        print(encoded)


if __name__ == "__main__":
    main()
