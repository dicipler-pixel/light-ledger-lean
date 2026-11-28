#!/usr/bin/env python3
"""Exact checks for report.md. No floating-point arithmetic is used."""

from collections import Counter
from itertools import combinations


def relaxed_difference_support(n, k):
    """The support Delta constructed in the no-go theorem (n odd).

    Returns None when the theorem's cardinality hypotheses fail. Otherwise
    Delta has size k(k-1)/2 and contains 1..min((n-1)//2, |Delta|).
    This is only a relaxation, NOT a claimed actual Sidon difference set.
    """
    assert n % 2 == 1
    p = (n - 1) // 2
    e = k * (k - 1) // 2
    if k < 0 or e > 2 * p:
        return None
    if e <= p:
        delta = set(range(1, e + 1))
    else:
        c = e - p
        delta = set(range(1, p + 1)) | {n - j for j in range(1, c + 1)}
    assert len(delta) == e
    assert set(range(1, min(p, e) + 1)) <= delta

    # Check all cyclic residue multiplicities and the exact C-Z identity.
    rho = [int(t in delta) + int(n - t in delta) for t in range(1, n)]
    assert set(rho) <= {0, 1, 2}
    assert sum(rho) == k * (k - 1)
    collisions = sum(x == 2 for x in rho)
    zeros = rho.count(0)
    assert collisions - zeros == k * (k - 1) - (n - 1)
    return delta


def pair_count(a):
    return Counter(x - y for x in a for y in a)


def check_homometric_example():
    a = (0, 1, 4, 10, 12, 17)
    b = (0, 1, 8, 11, 13, 17)
    ra, rb = pair_count(a), pair_count(b)
    assert ra == rb
    assert all(v <= 1 for d, v in ra.items() if d != 0)
    assert ra[0] == rb[0] == 6
    assert b != tuple(a[-1] - x for x in reversed(a))

    ta = Counter(sum(t) for t in combinations(a, 3))
    tb = Counter(sum(t) for t in combinations(b, 3))
    assert ta[22] == 2 and tb[22] == 1
    assert tb[25] == 2 and ta[25] < 2
    return ra, ta, tb


def main():
    checked = 0
    # Sidon difference-counting gives k(k-1)/2 <= N-1. This exact integer
    # bound avoids a floating-point decision or a square-root cutoff.
    for n in range(3, 202, 2):
        for k in range(0, n + 1):
            if k * (k - 1) // 2 > n - 1:
                continue
            delta = relaxed_difference_support(n, k)
            assert delta is not None
            checked += 1

    ra, ta, tb = check_homometric_example()
    positive = sorted(d for d in ra if d > 0)
    print(f"PASS: {checked} exact relaxed-support instances (odd N < 202)")
    print("PASS: homometric non-reflection Sidon example")
    print(f"  common positive difference support: {positive}")
    print(f"  triple-sum multiplicities at 22: A={ta[22]}, B={tb[22]}")
    print(f"  triple-sum multiplicities at 25: A={ta[25]}, B={tb[25]}")
    print("All checks use exact integer arithmetic. No relaxed support is asserted to be realizable.")


if __name__ == "__main__":
    main()
