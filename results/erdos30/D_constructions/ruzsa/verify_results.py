#!/usr/bin/env python3
"""Standard-library-only audit and consolidation of the Ruzsa search output.

This checks every emitted witness directly. Exhaustiveness itself is supplied by the
C++ loops (all primitive roots, all units, all gaps), not by this witness checker.
No floating-point operations occur.
"""
import csv
import json
import math
from pathlib import Path

INPUTS = [
    "results/ruzsa_independent_p199.csv",
    "results/ruzsa_parallel_p201_349.csv",
    # The first timed run's final p=487 line was truncated. It is excluded in
    # the cleaned p353_479 file and regenerated independently in p487.csv.
    "results/ruzsa_parallel_p353_479.csv",
    "results/ruzsa_parallel_p487.csv",
    "results/ruzsa_parallel_p491_499.csv",
]


def prime_divisors(n):
    ans = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            ans.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ans.append(n)
    return ans


def is_prime(n):
    return n >= 2 and len(prime_divisors(n)) == 1 and prime_divisors(n)[0] == n


def phi(n):
    ans = n
    for ell in prime_divisors(n):
        ans = ans // ell * (ell - 1)
    return ans


def primitive_by_enumeration(g, p):
    # Independently list the whole cyclic subgroup, rather than using the search's test.
    powers = set()
    x = 1
    for _ in range(1, p):
        x = x * g % p
        powers.add(x)
    return powers == set(range(1, p))


def base_by_crt_scan(p, g):
    """For each i, scan its arithmetic progression until the CRT solution is found."""
    k, v = p - 1, p * (p - 1)
    ans = []
    power = 1
    for i in range(1, p):
        power = power * g % p
        solutions = [a for a in range(i, v, k) if a % p == power]
        assert len(solutions) == 1
        (a,) = solutions
        assert a % k == i % k and a % p == pow(g, i, p)
        ans.append(a)
    assert len(set(ans)) == k
    return sorted(ans)


def read_oeis():
    ans = {}
    for line in Path("sources/a003022_b003022.txt").read_text().splitlines():
        if line and not line.startswith("#"):
            n, a = map(int, line.split())
            ans[n] = a
    return ans


def main():
    rows = []
    for path in INPUTS:
        with open(path, newline="") as f:
            rows.extend(list(csv.DictReader(f)))
    assert len(rows) == 94
    primes = []
    p = 3
    while p <= 499:
        if is_prime(p):
            primes.append(p)
        p += 2
    assert [int(r["p"]) for r in rows] == primes

    total_cases = 0
    best_delta = -1
    records = []
    record_certificates = []
    small_comparisons = []
    oeis = read_oeis()

    for r in rows:
        p, k, v, N = (int(r[x]) for x in ["p", "k", "v", "N"])
        g, u, G, cases = (int(r[x]) for x in ["g", "u", "G", "cases"])
        marks = list(map(int, r["marks"].split()))
        assert is_prime(p) and p % 2 == 1
        assert k == p - 1 and v == p * k and len(marks) == k
        assert primitive_by_enumeration(g, p)
        # Reconcile candidate counts with independent primitive-root and totient counts.
        root_count = sum(primitive_by_enumeration(x, p) for x in range(2, p))
        assert root_count == phi(k)
        assert cases == phi(k) * phi(v) == int(r["cases"])
        assert math.gcd(u, v) == 1
        total_cases += cases

        # Rederive the modular set by a CRT scan independent of both search formulas.
        base = base_by_crt_scan(p, g)
        residues = sorted(u * a % v for a in base)
        assert len(set(residues)) == k
        gaps = [(residues[(j + 1) % k] - residues[j]) % v for j in range(k)]
        assert max(gaps) == G
        assert N == v - G + 1
        # The normalized integer marks are a cyclic translate/cut of these residues.
        zero_based = sorted((a - 1) % v for a in marks)
        translations = [t for t in residues
                        if sorted((a - t) % v for a in residues) == zero_based]
        assert translations, (p, "marks are not a cut of the certified residues")
        assert marks == sorted(set(marks)) and marks[0] == 1 and marks[-1] == N

        modular_sums = set()
        for i, a in enumerate(residues):
            for b in residues[i:]:
                s = (a + b) % v
                assert s not in modular_sums, (p, "modular collision", s)
                modular_sums.add(s)
        assert len(modular_sums) == k * (k + 1) // 2

        positive_differences = set()
        integer_sums = set()
        for i, b in enumerate(marks):
            for a in marks[:i]:
                d = b - a
                assert d not in positive_differences, (p, "difference collision", d)
                positive_differences.add(d)
            for a in marks[i:]:
                s = a + b
                assert s not in integer_sums, (p, "sum collision", s)
                integer_sums.add(s)
        assert len(positive_differences) == k * (k - 1) // 2
        assert len(integer_sums) == k * (k + 1) // 2

        rootN = math.isqrt(N)
        assert rootN * rootN <= N < (rootN + 1) * (rootN + 1)
        delta = k - rootN
        r["floor_sqrt_N"] = str(rootN)
        r["lower_bound_h_minus_floor_sqrt"] = str(delta)
        r["A003022_optimal_N_same_k"] = str(oeis[k] + 1) if k in oeis else ""
        r["N_excess_over_A003022_same_k"] = str(N - oeis[k] - 1) if k in oeis else ""
        # A003022 goes through 28 marks, and a(28)+1=586.
        h_tab = max((n for n, a in oeis.items() if a + 1 <= N), default=None) if N <= 586 else None
        r["tabulated_h_at_this_N"] = str(h_tab) if h_tab is not None else ""

        if N <= 586:
            small_comparisons.append({
                "p": p, "k": k, "N_Ruzsa_affine": N,
                "A003022_optimal_N_same_k": oeis[k] + 1,
                "N_excess": N - oeis[k] - 1,
                "h_from_tabulated_A003022_at_this_N": h_tab,
            })
        if delta > best_delta:
            best_delta = delta
            records.append({"p": p, "k": k, "N": N, "floor_sqrt_N": rootN,
                            "construction_lower_deviation": delta,
                            "first_or_tied": "new strict record in increasing p"})
        elif delta == best_delta:
            records.append({"p": p, "k": k, "N": N, "floor_sqrt_N": rootN,
                            "construction_lower_deviation": delta,
                            "first_or_tied": "tie of current record"})
        # Retain only strict record witnesses (the table above also exposes ties).
        prior_best = max((c["lower_deviation"] for c in record_certificates), default=-1)
        if delta > prior_best:
            record_certificates.append({
                "p": p, "g": g, "u": u, "v": v, "k": k, "N": N,
                "largest_gap": G, "gap_index": gaps.index(G),
                "floor_sqrt_N": rootN, "lower_deviation": delta,
                "modular_residues": residues, "integer_marks": marks,
                "modular_sum_count": len(modular_sums),
                "integer_difference_count": len(positive_differences),
                "integer_sum_count": len(integer_sums),
            })

    assert total_cases == 381486362
    # Strict records only, not ties, for the compact report table.
    strict = []
    last = -1
    for r in rows:
        p, k, N = int(r["p"]), int(r["k"]), int(r["N"])
        delta = int(r["lower_bound_h_minus_floor_sqrt"])
        if delta > last:
            last = delta
            strict.append({"p": p, "g": int(r["g"]), "u": int(r["u"]),
                           "v": int(r["v"]), "G": int(r["G"]),
                           "k": k, "N": N, "floor_sqrt_N": int(r["floor_sqrt_N"]),
                           "lower_deviation": delta})
    assert strict[-1] == {"p": 397, "g": 5, "u": 59, "v": 157212, "G": 5380,
                          "k": 396, "N": 151833, "floor_sqrt_N": 389,
                          "lower_deviation": 7}
    assert best_delta == 7

    out_fields = list(rows[0].keys())
    with open("results/ruzsa_all_p499.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=out_fields)
        w.writeheader()
        w.writerows(rows)
    Path("certificates/strict_records.json").write_text(json.dumps({
        "meaning": "Each integer_marks list certifies h(N)>=k; lower_deviation=k-isqrt(N) is not an assertion that h(N)=k.",
        "records": record_certificates,
    }, indent=2) + "\n")
    Path("results/summary.json").write_text(json.dumps({
        "prime_range": "all odd primes 3 <= p <= 499",
        "prime_count": len(rows), "root_unit_candidates": total_cases,
        "largest_construction_lower_deviation": best_delta,
        "strict_records_in_increasing_p": strict,
        "small_exact_table_comparisons": small_comparisons,
        "all_selected_witnesses_directly_verified": True,
    }, indent=2) + "\n")
    print(f"verified {len(rows)} primes and {total_cases} candidate-count identities")
    print("all 94 modular/integer witnesses pass CRT, gap, sum, and difference checks")
    print(f"largest construction lower deviation: {best_delta}")
    for x in strict:
        print(x)


if __name__ == "__main__":
    main()
