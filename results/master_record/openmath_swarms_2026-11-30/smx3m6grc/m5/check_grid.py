#!/usr/bin/env python3
"""Independent finite check of the data needed by note_grid_k33.md, section 2."""
from itertools import combinations


def rank2(a):
    # Matrix bits: 8*a11 + 4*a12 + 2*a21 + a22.
    return (a & 15) != 0 and (((a >> 3) & 1) * (a & 1) != ((a >> 2) & 1) * ((a >> 1) & 1))


def span2(x, y):
    return frozenset((0, x, y, x ^ y))


# Two distinct nonzero vectors are independent over F_2.
subspaces = sorted({span2(x, y) for x in range(1, 16) for y in range(x + 1, 16)})
assert len(subspaces) == 35, len(subspaces)
complementary = [(u, v) for u, v in combinations(subspaces, 2) if (u & v) == {0}]
gl2 = frozenset(a for a in range(16) if rank2(a))
exact = [(u, v) for u, v in complementary if (u | v) - {0} == gl2]
print("2-dimensional F_2-subspaces:", len(subspaces))
print("unordered complementary pairs:", len(complementary))
print("pairs whose six nonzero vectors are exactly GL_2(F_2):", len(exact))
for u, v in exact:
    print("witness:", sorted(u), sorted(v))
rank1 = frozenset(a for a in range(1, 16) if not rank2(a))
print("nonzero rank-1 matrices:", len(rank1))
print("full-rank matrices:", len(gl2))
print("binary matroid required by all matrices: rank 4, 16 elements, one loop")
print("nonzero projective model: PG(3,2), 15 elements, with a 9/6 determinant-rank partition")
