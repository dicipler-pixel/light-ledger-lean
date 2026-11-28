#!/usr/bin/env python3
"""Exact sanity checks for the Ruzsa fixed-prime flatness theorem.

Only Python/sympy integer arithmetic is used.  This is a finite sanity check,
not any part of the infinite proof in fixed_modulus_report.md.
"""
from sympy import primerange, is_primitive_root


def ruzsa(q: int) -> tuple[list[int], int, int]:
    g = next(x for x in range(2, q) if is_primitive_root(x, q))
    k, v = q - 1, q * (q - 1)
    R = []
    for i in range(1, q):
        gi = pow(g, i, q)
        t = (i - gi) % q
        a = (i + t * k) % v
        assert a % k == i % k and a % q == gi
        R.append(a)
    return R, g, v


checks = 0
for q in primerange(3, 100):
    R, g, N = ruzsa(q)
    k = q - 1
    assert len(R) == len(set(R)) == k and min(R) >= 0 and max(R) < N

    # Two independent formulations of modular and integer Sidon.
    modular_sums = [(a + b) % N for i, a in enumerate(R) for b in R[i:]]
    assert len(modular_sums) == len(set(modular_sums)) == k * (k + 1) // 2
    A = sorted(R)
    positive_differences = [a - b for i, a in enumerate(A) for b in A[:i]]
    assert len(positive_differences) == len(set(positive_differences)) == k * (k - 1) // 2

    # Exact square-root bracket, without evaluating a float square root.
    assert k * k < N  # k^2 < N, since q > 1.
    assert 4 * N < (2 * k + 1) ** 2  # sqrt(N) < k + 1/2.

    # Every divisor modulus, not just primes, has exactly flat class counts.
    for m in range(1, k + 1):
        if k % m:
            continue
        counts = [sum(a % m == r for a in R) for r in range(m)]
        assert counts == [k // m] * m, (q, m, counts)
        # The local ordered same-class collision count is Cauchy-minimal.
        Q = sum(n * (n - 1) for n in counts)
        assert Q == k * (k // m - 1)
        checks += 1
    print(f"q={q:2d}, g={g:2d}, k={k:2d}, N={N:4d}: Sidon and brackets ok")
print(f"PASS: exact flatness in {checks} (q,m) cases; no floats, no timeouts")
