#!/usr/bin/env python3
"""Exact integer checks for the identities in the non-kernel methods report.

No numerical optimisation, floating point, or probabilistic test is used.
All Sidon subsets of [0,N-1], N <= 9, are checked exhaustively.
"""
from collections import Counter
from itertools import combinations, product


def sidon(A):
    sums = Counter(a + b for i, a in enumerate(A) for b in A[i:])
    return max(sums.values(), default=0) <= 1


def energy(A, modulus=None):
    if modulus is None:
        return sum((a + b == c + d) for a, b, c, d in product(A, repeat=4))
    return sum(((a + b - c - d) % modulus == 0)
               for a, b, c, d in product(A, repeat=4))


def check_set(A, N):
    k = len(A)
    if k == 0:
        return
    E = energy(A)
    assert E == 2 * k * k - k, (A, E)

    # The four-variable Sidon equation tensor is not diagonal off the
    # main diagonal: it has 2*k*(k-1) off-diagonal ones.
    tensor_ones = sum((a + b == c + d) for a, b, c, d in product(A, repeat=4))
    diagonal_ones = sum((2 * a == 2 * a) for a in A)
    assert tensor_ones - diagonal_ones == 2 * k * (k - 1)

    # Sidon => no nontrivial 3-term progression.
    for a, b, c in product(A, repeat=3):
        if len({a, b, c}) > 1:
            assert a + c != 2 * b, (A, a, b, c)

    # Independent uniform X,Y on A: the exact distribution of X-Y.
    diff = Counter(a - b for a in A for b in A)
    assert diff[0] == k
    assert len(diff) == 1 + k * (k - 1)
    assert all(v == 1 for x, v in diff.items() if x != 0)
    assert sum(diff.values()) == k * k
    assert min(diff, default=0) >= -(N - 1) and max(diff, default=0) <= N - 1

    # Modular energy excess and the combinatorial bound in the report.
    for M in range(max(1, N), N + 3):
        n = Counter((a - b) % M for a in A for b in A)
        n.pop(0, None)
        D = sum(v * (v - 1) for v in n.values())
        assert energy(A, M) - E == D, (A, M, energy(A, M), E, D)
        U = len(n)
        C = sum(v - 1 for v in n.values())
        assert C == k * (k - 1) - U
        assert D >= 2 * C
        assert k * (k - 1) <= M - 1 + D // 2  # strengthened only when D even
        # The stated rational form holds without relying on integer division.
        assert 2 * k * (k - 1) <= 2 * (M - 1) + D
        if M == N:
            # At the ambient length, n_x=r(x)+r(N-x) is at most two.
            assert set(n.values()) <= {1, 2}
            C2 = sum(v == 2 for v in n.values())
            Z = (N - 1) - U
            assert D == 2 * C2
            assert k * (k - 1) == N - 1 + C2 - Z


def primitive_root(p):
    for g in range(2, p):
        if len({pow(g, i, p) for i in range(1, p)}) == p - 1:
            return g
    raise AssertionError(p)


def check_ruzsa(p):
    """CRT form of Ruzsa's construction, with exact flat CRT residues."""
    g = primitive_root(p)
    qm1 = p - 1
    v = p * qm1
    A = []
    for i in range(1, p):
        target = pow(g, i, p)
        a = next(x for x in range(v) if x % qm1 == i % qm1 and x % p == target)
        A.append(a)
    A = tuple(A)
    k = len(A)
    assert sidon(A)
    assert energy(A, v) == 2 * k * k - k  # modular Sidon too
    for m in range(1, qm1 + 1):
        if qm1 % m == 0:
            residues = Counter(a % m for a in A)
            assert len(residues) == m
            assert set(residues.values()) == {qm1 // m}
    return 1


def main():
    tested = 0
    for N in range(1, 10):
        universe = range(N)
        for mask in range(1 << N):
            A = tuple(x for x in universe if mask >> x & 1)
            if sidon(A):
                check_set(A, N)
                tested += 1
    perfect = [(7, (0, 1, 3)), (13, (0, 1, 3, 9))]
    for v, A in perfect:
        k = len(A)
        differences = Counter((a - b) % v for a in A for b in A if a != b)
        assert len(differences) == v - 1
        assert set(differences.values()) == {1}
        assert k * (k - 1) == v - 1
        assert sidon(A)  # representatives are also integer Sidon sets
        check_set(A, v)
        tested += 1
    ruzsa_tested = sum(check_ruzsa(p) for p in (3, 5, 7, 11, 13))
    print(f"PASS: {tested} integer Sidon configurations; all identities and bounds held exactly")
    print("PASS: (v,k)=(7,3),(13,4) are perfect ordered-difference sets")
    print(f"PASS: {ruzsa_tested} CRT/Ruzsa constructions are modular and integer Sidon with flat divisor residues")


if __name__ == "__main__":
    main()
