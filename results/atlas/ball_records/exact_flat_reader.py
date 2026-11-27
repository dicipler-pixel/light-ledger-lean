#!/usr/bin/env python3
"""Exact checks for eye 11's tetrahedral (flat) reader.

Adapted from SHAPE-AUDIT-01's reach_tet, but all coordinates are integers.
No floating point, numerical tolerance, random numbers, or third-party imports.
"""
from itertools import product
from fractions import Fraction

D = (1, 1, 1)
GENS = ((1, 0, 0), (-1, 0, 0),
        (0, 1, 0), (0, -1, 0),
        (0, 0, 1), (0, 0, -1), D, tuple(-v for v in D))
MAX_DEPTH = 20
NORM_CHECK_RADIUS = 20


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def canon(v):
    """The min-zero representative used by the record's reach_tet."""
    m = min(v)
    return tuple(x - m for x in v)


def original_step(v, i, sign):
    w = list(v)
    w[i] += sign
    return canon(w)


def to_three(v):
    """Section Z^4/Z(1,1,1,1) -> Z^3: subtract the fourth entry."""
    return (v[0] - v[3], v[1] - v[3], v[2] - v[3])


def from_three(a):
    return canon((a[0], a[1], a[2], 0))


def forms(a):
    x, y, z = a
    return (x - y - z, x + y - z, x - y + z)


def inverse_forms(u, v, w):
    # Integral exactly when u, v, w have one common parity.
    assert (u - v) % 2 == 0 and (v - w) % 2 == 0
    return ((v + w) // 2, (v - u) // 2, (w - u) // 2)


def word_norm(a):
    return max(map(abs, forms(a)))


def median_norm(a):
    """min_t (|t| + ||a-t*(1,1,1)||_1), evaluated at a median."""
    r = sorted((0,) + tuple(a))
    return r[2] + r[3] - r[0] - r[1]


def oscillation(a):
    """Log-book oscillation: twice the simplex Hilbert distance, unit logs."""
    r = (0,) + tuple(a)
    return max(r) - min(r)


def depth_formula(n):
    return n**3 + (n + 1)**3


def shell_formula(n):
    return 1 if n == 0 else 6*n*n + 2


def ball_tree_formula(n):
    # The record's three-arm, six-generator nonbacktracking tree.
    return (3*5**n - 1)//2


# Reproduce the book action and the three-coordinate action breadth-first.
original_levels = [[(0, 0, 0, 0)]]
original_seen = set(original_levels[0])
three_levels = [[(0, 0, 0)]]
three_seen = set(three_levels[0])
for depth in range(1, MAX_DEPTH + 1):
    next_original = []
    for v in original_levels[-1]:
        for i in range(4):
            for sign in (1, -1):
                w = original_step(v, i, sign)
                if w not in original_seen:
                    original_seen.add(w)
                    next_original.append(w)
    original_levels.append(next_original)

    next_three = []
    for a in three_levels[-1]:
        for g in GENS:
            b = add(a, g)
            if b not in three_seen:
                three_seen.add(b)
                next_three.append(b)
    three_levels.append(next_three)

# Enumerate shells independently from the closed-form norm.  If Q(a) <= n,
# the inverse-form formulas imply |x|,|y|,|z| <= n, so the box is complete.
box = product(range(-MAX_DEPTH, MAX_DEPTH + 1), repeat=3)
shells_from_norm = {n: set() for n in range(MAX_DEPTH + 1)}
median_checked = 0
for a in box:
    q = word_norm(a)
    assert q == median_norm(a)
    assert oscillation(a) <= q <= 2*oscillation(a)
    median_checked += 1
    if q <= MAX_DEPTH:
        u, v, w = forms(a)
        assert (u - v) % 2 == 0 and (v - w) % 2 == 0
        assert inverse_forms(u, v, w) == a
        shells_from_norm[q].add(a)
assert median_checked == (2*NORM_CHECK_RADIUS + 1)**3

for n in range(MAX_DEPTH + 1):
    original_ball = set().union(*map(set, original_levels[:n+1]))
    three_ball = set().union(*map(set, three_levels[:n+1]))
    norm_ball = set().union(*map(set, (shells_from_norm[k] for k in range(n+1))))
    assert set(three_levels[n]) == shells_from_norm[n]
    assert three_ball == norm_ball
    assert set(map(from_three, three_ball)) == original_ball
    assert set(map(to_three, original_ball)) == three_ball
    assert all(word_norm(a) == n for a in three_levels[n])
    assert len(original_ball) == len(three_ball) == depth_formula(n)
    assert len(three_levels[n]) == shell_formula(n)

# Every pair of integer book translations commutes on the nose.
for g in GENS:
    for h in GENS:
        assert sub(sub(add(add((0, 0, 0), g), h), g), h) == (0, 0, 0)

print("Exact flat-reader certificate; MAX_DEPTH =", MAX_DEPTH)
print("median norm = three-form norm on all", median_checked,
      "triples in [-20,20]^3; no mismatches")
print("oscillation <= word norm <= 2*oscillation on the same triples")
assert word_norm((1, 0, 0)) == oscillation((1, 0, 0)) == 1
assert word_norm((1, 1, 0)) == 2 and oscillation((1, 1, 0)) == 1
print("both comparison constants are attained: a=(1,0,0) and a=(1,1,0)")
print("original four-book states and three-coordinate states: identical at every depth")
print("columns: depth | exact-depth shell | cumulative flat states | n^3+(n+1)^3 | ball tree")
for n in range(MAX_DEPTH + 1):
    flat_total = sum(map(len, three_levels[:n+1]))
    print(f"{n:2d} | {len(three_levels[n]):5d} | {flat_total:6d} | "
          f"{depth_formula(n):6d} | {ball_tree_formula(n)}")
print("record prefix [1,9,35,91,189]: reproduced exactly")
print("at depth 4, tree/flat =", Fraction(ball_tree_formula(4), depth_formula(4)))
print("all 64 ordered generator-pair commutators: zero")
print("all assertions passed")
