#!/usr/bin/env python3
"""Exact checks for report.md. No floating-point arithmetic is used."""
from fractions import Fraction

EXAMPLES = [
    (3, (0, 1)),
    (7, (0, 1, 3)),
    (13, (0, 1, 4, 6)),
    (21, (0, 1, 6, 8, 18)),
    (31, (0, 1, 3, 8, 12, 18)),
]


def bareiss_det(matrix):
    """Determinant of an integer matrix by exact Bareiss elimination."""
    a = [row[:] for row in matrix]
    n = len(a)
    sign = 1
    previous = 1
    for col in range(n - 1):
        pivot_row = next((r for r in range(col, n) if a[r][col]), None)
        if pivot_row is None:
            return 0
        if pivot_row != col:
            a[col], a[pivot_row] = a[pivot_row], a[col]
            sign = -sign
        pivot = a[col][col]
        for i in range(col + 1, n):
            for j in range(col + 1, n):
                numerator = a[i][j] * pivot - a[i][col] * a[col][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][col] = 0
        previous = pivot
    return sign * a[-1][-1]


for q, residues in EXAMPLES:
    k = len(residues)
    D = set(residues)
    assert q == k * k - k + 1
    ordered_differences = {(a - b) % q for a in D for b in D if a != b}
    assert ordered_differences == set(range(1, q))

    # Equation (4), evaluated at p = 2m, entirely over the rationals.
    sampled = {}
    for m in range(1, 5):
        sampled[2 * m] = Fraction(
            k ** (2 * m) + (q - 1) * (k - 1) ** m,
            q * k ** m,
        )
    assert sampled[2] == 1
    assert sampled[4] == 2 - Fraction(1, k)  # equals I_4 / k^2 by (1)

    # Exact circulant determinant, independently checking equation (7).
    circulant = [[int((j - i) % q in D) for j in range(q)] for i in range(q)]
    determinant = bareiss_det(circulant)
    assert determinant * determinant == k * k * (k - 1) ** (q - 1)
    print(
        f"q={q:2d}, k={k}, perfect differences: OK; "
        f"T2={sampled[2]}, T4={sampled[4]}, T6={sampled[6]}, "
        f"T8={sampled[8]}, det^2: OK"
    )

# Exhaustive independent check of the modular-wrap identities (8) and (9).
checked_sidon_sets = 0
for n in range(2, 10):
    for mask in range(1, 1 << n):
        A = [i for i in range(n) if mask & (1 << i)]
        k = len(A)
        positive_differences = [A[j] - A[i] for i in range(k) for j in range(i + 1, k)]
        if len(set(positive_differences)) != len(positive_differences):
            continue
        checked_sidon_sets += 1
        multiplicities = [0] * n
        for a in A:
            for b in A:
                multiplicities[(a - b) % n] += 1
        assert multiplicities[0] == k
        assert max(multiplicities[1:]) <= 2
        C = sum(v == 2 for v in multiplicities[1:])
        Z = sum(v == 0 for v in multiplicities[1:])
        D = sum(v * (v - 1) for v in multiplicities[1:])
        modular_energy = sum(v * v for v in multiplicities)
        assert D == 2 * C
        assert k * (k - 1) == n - 1 + C - Z
        assert modular_energy == 2 * k * k - k + D
        assert k * (k - 1) <= n - 1 + D // 2

print(f"Modular-wrap identities: PASS on {checked_sidon_sets} nonempty Sidon sets (N <= 9).")
print("All exact arithmetic checks passed.")
