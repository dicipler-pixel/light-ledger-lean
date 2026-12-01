#!/usr/bin/env python3
"""Exact F2 checks for the matrix-rank versus matroid-rank distinction.

Ground labels 0..15 encode (a11,a12,a21,a22) in bits 3,2,1,0,
as in results/vp_vnp/note_grid_k33.md.
"""

from itertools import combinations


def matrix_rank(x):
    if x == 0:
        return 0
    a11 = (x >> 3) & 1
    a12 = (x >> 2) & 1
    a21 = (x >> 1) & 1
    a22 = x & 1
    return 2 if (a11 & a22) ^ (a12 & a21) else 1


def T(x):
    """Invertible F2-linear map X -> X + a11*E22."""
    return x ^ ((x >> 3) & 1)


def vector_rank(vectors):
    """F2 rank of a set of 4-bit vectors, by exact Gaussian elimination."""
    pivots = [0, 0, 0, 0]
    for value in vectors:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivots[pivot]:
                x ^= pivots[pivot]
            else:
                pivots[pivot] = x
                break
    return sum(bool(x) for x in pivots)


def is_subspace_two(s):
    return (
        len(s) == 4
        and 0 in s
        and all((a ^ b) in s for a in s for b in s)
        and vector_rank(s) == 2
    )


def complementary(u, v):
    return len({a ^ b for a in u for b in v}) == 16


def fset(s):
    return frozenset(s)


U = fset({0, 6, 11, 13})
V = fset({0, 7, 9, 14})
GL2 = fset(x for x in range(16) if matrix_rank(x) == 2)

# T is a permutation (indeed an involution) and hence a linear automorphism.
assert len({T(x) for x in range(16)}) == 16
assert all(T(T(x)) == x for x in range(16))

# It preserves every rank of the full binary column matroid, not merely bases.
for size in range(17):
    for subset_tuple in combinations(range(16), size):
        subset = fset(subset_tuple)
        image = fset(T(x) for x in subset)
        assert vector_rank(subset) == vector_rank(image)
print("PASS: T preserves matroid rank for all 65,536 subsets")

# The matrix-rank metric is nevertheless changed.
for a, b in [(0, 8), (0, 9)]:
    print(
        f"pair ({a},{b}): matrix difference rank={matrix_rank(a ^ b)}, "
        f"matroid rank={vector_rank({a, b})}"
    )
assert matrix_rank(0 ^ 8) == 1
assert matrix_rank(T(0) ^ T(8)) == matrix_rank(0 ^ 9) == 2
assert vector_rank({0, 8}) == vector_rank({0, 9}) == 1

# Independent reconstruction of the 35 two-dimensional subspaces.
subspaces = set()
for a in range(1, 16):
    for b in range(a + 1, 16):
        candidate = fset({0, a, b, a ^ b})
        if is_subspace_two(candidate):
            subspaces.add(candidate)
subspaces = sorted(subspaces, key=lambda s: sorted(s))
assert len(subspaces) == 35
print("two-dimensional subspaces:", len(subspaces))

complementary_pairs = [
    (u, v)
    for i, u in enumerate(subspaces)
    for v in subspaces[i + 1 :]
    if complementary(u, v)
]
assert len(complementary_pairs) == 280
print("complementary unordered pairs:", len(complementary_pairs))


def gl2_decomposition(u, v):
    return ((u | v) - {0}) == GL2


gl2_pairs = [(u, v) for u, v in complementary_pairs if gl2_decomposition(u, v)]
assert len(gl2_pairs) == 1 and fset(gl2_pairs[0]) == fset((U, V))
print("unique GL2 pair:", [sorted(s) for s in gl2_pairs[0]])

# Complementarity is matroid-visible; the GL2 union condition is not invariant.
assert is_subspace_two(U) and is_subspace_two(V)
assert complementary(U, V) and vector_rank(U | V) == 4
assert gl2_decomposition(U, V)
TU = fset(T(x) for x in U)
TV = fset(T(x) for x in V)
print("T(U):", sorted(TU), "T(V):", sorted(TV))
print("matrix ranks in T(U):", {x: matrix_rank(x) for x in sorted(TU)})
assert is_subspace_two(TU) and is_subspace_two(TV)
assert complementary(TU, TV) and vector_rank(TU | TV) == 4
assert not gl2_decomposition(TU, TV)
print("original pair: complementary=True, GL2 decomposition=True")
print("T-image pair: complementary=True, GL2 decomposition=False")
print("PASS: same underlying matroid, different matrix-rank decoration")
