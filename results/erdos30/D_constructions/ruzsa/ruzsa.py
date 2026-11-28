#!/usr/bin/env python3
"""Exact Ruzsa Sidon-set constructions and exhaustive affine-orbit search.

All decisions use Python integers. A certificate is a set of marks in {1,...,N}.
The independent check rederives everything from p,g,u.
"""
from __future__ import annotations
import argparse
import csv
import json
import math
from pathlib import Path
from sympy import factorint, primerange


def is_primitive_root(g: int, p: int) -> bool:
    """Decide primitivity using prime divisors of p-1 and exact modular powers."""
    if math.gcd(g, p) != 1:
        return False
    return all(pow(g, (p - 1) // ell, p) != 1 for ell in factorint(p - 1))


def primitive_roots(p: int) -> list[int]:
    return [g for g in range(2, p) if is_primitive_root(g, p)]


def ruzsa_residues(p: int, g: int) -> list[int]:
    """CRT: a_i = i (mod p-1), a_i = g^i (mod p), i=1,...,p-1."""
    assert p >= 3 and is_primitive_root(g, p)
    v = p * (p - 1)
    ans = []
    power = 1
    for i in range(1, p):
        power = power * g % p
        # Inverse of p-1 modulo p is -1. a=i+t(p-1), t=i-g^i (mod p).
        t = (i - power) % p
        a = (i + t * (p - 1)) % v
        assert a % (p - 1) == i % (p - 1)
        assert a % p == power
        ans.append(a)
    assert len(set(ans)) == p - 1
    return sorted(ans)


def rescale(residues: list[int], u: int, v: int) -> list[int]:
    assert math.gcd(u, v) == 1
    return sorted((u * a) % v for a in residues)


def gap_data(residues: list[int], v: int) -> tuple[int, int]:
    """Return (largest cyclic gap, index at which that gap starts)."""
    k = len(residues)
    gaps = [(residues[(j + 1) % k] - residues[j]) % v for j in range(k)]
    gap = max(gaps)
    return gap, gaps.index(gap)


def cut_at_gap(residues: list[int], v: int, gap_index: int) -> list[int]:
    """Cut immediately after residues[gap_index], normalize min=0, then min=1."""
    start = residues[(gap_index + 1) % len(residues)]
    zero_based = sorted((a - start) % v for a in residues)
    assert zero_based[0] == 0
    return [a + 1 for a in zero_based]


def check_modular_sidon(residues: list[int], v: int) -> None:
    """Brute-force every unordered pair, including repeated summands."""
    seen: dict[int, tuple[int, int]] = {}
    for i, a in enumerate(residues):
        for b in residues[i:]:
            s = (a + b) % v
            pair = (a, b)
            if s in seen:
                raise AssertionError(f"modular sum collision mod {v}: {seen[s]}, {pair}, sum {s}")
            seen[s] = pair
    assert len(seen) == len(residues) * (len(residues) + 1) // 2


def check_integer_sidon(marks: list[int], N: int) -> None:
    """Independent direct checks of interval bounds, positive differences and sums."""
    assert marks == sorted(set(marks))
    assert marks and marks[0] == 1 and marks[-1] <= N
    differences: dict[int, tuple[int, int]] = {}
    for i, b in enumerate(marks):
        for a in marks[:i]:
            d = b - a
            if d in differences:
                raise AssertionError(f"integer difference collision: {differences[d]}, {(a,b)}, d={d}")
            differences[d] = (a, b)
    k = len(marks)
    assert len(differences) == k * (k - 1) // 2
    sums = {a + b for i, a in enumerate(marks) for b in marks[i:]}
    assert len(sums) == k * (k + 1) // 2


def search_prime(p: int, all_units: bool) -> tuple[dict, list[dict]]:
    """Exhaust all primitive roots and requested unit multipliers for one prime."""
    v = p * (p - 1)
    units = [u for u in range(1, v) if math.gcd(u, v) == 1] if all_units else [1]
    roots = primitive_roots(p)
    best = None
    per_root = []
    tested = 0
    for g in roots:
        base = ruzsa_residues(p, g)
        root_best = None
        for u in units:
            residues = rescale(base, u, v)
            gap, j = gap_data(residues, v)
            marks = cut_at_gap(residues, v, j)
            N = marks[-1]
            tested += 1
            candidate = {
                "p": p, "v": v, "k": p - 1, "g": g, "u": u,
                "largest_gap": gap, "gap_index": j, "N": N,
                "marks": marks,
            }
            key = (N, g, u, marks)
            if root_best is None or key < root_best[0]:
                root_best = (key, candidate)
            if best is None or key < best[0]:
                best = (key, candidate)
        per_root.append(root_best[1])
    assert best is not None
    cert = best[1]
    # Cross-check N by N=v-G+1 and rederive the exact transformed set.
    residues = rescale(ruzsa_residues(p, cert["g"]), cert["u"], v)
    gap, j = gap_data(residues, v)
    marks = cut_at_gap(residues, v, j)
    assert cert["N"] == v - gap + 1 == marks[-1]
    assert cert["largest_gap"] == gap and cert["marks"] == marks
    check_modular_sidon(residues, v)
    check_integer_sidon(marks, cert["N"])
    cert["tested_root_unit_pairs"] = tested
    cert["unit_orbit_exhaustive"] = all_units
    cert["residues"] = residues
    return cert, per_root


def verify_certificate(cert: dict) -> None:
    p, g, u, v = cert["p"], cert["g"], cert["u"], cert["v"]
    assert v == p * (p - 1)
    assert len(cert["marks"]) == p - 1
    residues = rescale(ruzsa_residues(p, g), u, v)
    assert residues == cert["residues"]
    check_modular_sidon(residues, v)
    gap, j = gap_data(residues, v)
    assert gap == cert["largest_gap"] and j == cert["gap_index"]
    marks = cut_at_gap(residues, v, j)
    assert marks == cert["marks"]
    assert cert["N"] == v - gap + 1 == marks[-1]
    check_integer_sidon(marks, cert["N"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pmin", type=int, default=3)
    ap.add_argument("--pmax", type=int, required=True)
    ap.add_argument("--all-units", action="store_true",
                    help="exhaust all gcd(u,v)=1, not merely standard u=1")
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    certificates = []
    for p in primerange(args.pmin, args.pmax + 1):
        cert, _ = search_prime(p, args.all_units)
        verify_certificate(cert)
        certificates.append(cert)
        print(f"p={p:4d} k={p-1:4d} v={cert['v']:8d} N={cert['N']:8d} "
              f"g={cert['g']:4d} u={cert['u']:8d} G={cert['largest_gap']:6d} "
              f"cases={cert['tested_root_unit_pairs']:8d}", flush=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({
        "construction": "Ruzsa R(p,g): CRT(i,g^i), i=1,...,p-1; unit scaling then largest-gap cyclic cut",
        "all_units": args.all_units,
        "certificates": certificates,
    }, indent=2) + "\n")
    with args.output.with_suffix(".csv").open("w", newline="") as f:
        fields = ["p", "k", "v", "N", "g", "u", "largest_gap", "gap_index",
                  "tested_root_unit_pairs", "unit_orbit_exhaustive"]
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(certificates)


if __name__ == "__main__":
    main()
