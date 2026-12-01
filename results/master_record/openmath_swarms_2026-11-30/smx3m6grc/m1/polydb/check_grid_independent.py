"""Exact F_2 checks complementing, not replacing, the polyDB queries."""
from itertools import combinations


def matrix_rank(x):
    if x == 0:
        return 0
    # x = 8*a11 + 4*a12 + 2*a21 + a22; over F_2 det=-det.
    det = (((x >> 3) & 1) & (x & 1)) ^ (((x >> 2) & 1) & ((x >> 1) & 1))
    return 2 if det else 1


def span2(a, b):
    return frozenset((0, a, b, a ^ b))


subspaces = set()
for a, b in combinations(range(1, 16), 2):
    if a != b:
        subspaces.add(span2(a, b))
assert len(subspaces) == 35
GL = frozenset(x for x in range(16) if matrix_rank(x) == 2)
assert GL == frozenset((6, 7, 9, 11, 13, 14))
rank1 = frozenset(x for x in range(16) if matrix_rank(x) == 1)
assert len(rank1) == 9

complementary = []
union_GL = []
for U, V in combinations(sorted(subspaces, key=lambda z: sorted(z)), 2):
    if U & V == {0}:
        complementary.append((U, V))
        if (U | V) - {0} == GL:
            union_GL.append((U, V))
assert len(complementary) == 280
assert len(union_GL) == 1
U, V = union_GL[0]
print("35 subspaces; 280 unordered complementary pairs; unique GL pair")
print("U =", sorted(U), "V =", sorted(V))

cells = [u ^ v for u in U for v in V]
assert len(set(cells)) == 16
pos = {}
for i, u in enumerate(U):
    for j, v in enumerate(V):
        pos[u ^ v] = (i, j)
for A, B in combinations(range(16), 2):
    same_rook_line = pos[A][0] == pos[B][0] or pos[A][1] == pos[B][1]
    assert (matrix_rank(A ^ B) == 2) == same_rook_line
print("all 120 pairs: matrix rank 2 iff same row or column")

# Swap input bits 0 and 1. This is an invertible linear coordinate map,
# hence an automorphism of the full rank-4 binary vector matroid.
def swap01(x):
    y = x & ~0b11
    y |= ((x & 0b01) << 1) | ((x & 0b10) >> 1)
    return y
assert swap01(9) == 10
assert matrix_rank(9) == 2 and matrix_rank(10) == 1
assert len({swap01(x) for x in range(16)}) == 16
print("matroid automorphism 9 -> 10 sends matrix rank 2 -> 1: rank labels are extra data")
print("PASS")
