#!/usr/bin/env python3
"""Exact finite checks for the SingerFibre premise-deletion examples.

This is not an ATP run and prints no SZS status.  Every universe and every
quantifier checked below is finite and explicit.
"""


def root_model(name, universe, indices, values, p, add):
    """Check the untyped FOF encoding's finite interpretation."""
    universe = tuple(universe)
    indices = frozenset(indices)
    values = frozenset(values)
    assert all(p(x) in values for x in indices), "p sort axiom"
    assert all(add(x, y) in indices for x in indices for y in indices), "add sort axiom"

    p_injective = all(
        p(x) != p(y) or x == y for x in indices for y in indices
    )
    left_cancels = all(
        add(x, y) != add(x, z) or y == z
        for x in indices for y in indices for z in indices
    )

    def image(pair):
        i, r = pair
        return p(i), p(add(i, r))

    pairs = [(i, r) for i in indices for r in indices]
    collisions = [
        (u, v, image(u))
        for u in pairs for v in pairs
        if u != v and image(u) == image(v)
    ]
    print(f"{name}: p_injective={p_injective}, left_cancels={left_cancels}")
    print(f"  first root/length collision: {collisions[0] if collisions else None}")
    return p_injective, left_cancels, collisions


# Delete p-injectivity but retain two-sided sort closure and XOR cancellation.
pinj, cancel, collisions = root_model(
    "without p injectivity",
    universe=(0, 1, 2),
    indices=(0, 1),
    values=(2,),
    p=lambda x: 2,
    add=lambda x, y: (x ^ y) if x in (0, 1) and y in (0, 1) else 0,
)
assert not pinj and cancel
assert any((u, v) == ((0, 0), (1, 0)) for u, v, _ in collisions)


# Delete additive cancellation.  Boolean OR is associative, commutative, and
# has identity 0; p is the identity and therefore injective.
def boolean_or(x, y):
    return int(bool(x) or bool(y))


pinj, cancel, collisions = root_model(
    "without left cancellation",
    universe=(0, 1), indices=(0, 1), values=(0, 1),
    p=lambda x: x, add=boolean_or,
)
assert pinj and not cancel
assert any((u, v) == ((1, 0), (1, 1)) for u, v, _ in collisions)
assert all(boolean_or(boolean_or(x, y), z) == boolean_or(x, boolean_or(y, z))
           for x in (0, 1) for y in (0, 1) for z in (0, 1))
assert all(boolean_or(0, x) == x and boolean_or(x, 0) == x for x in (0, 1))


def fibre_model(name, n, m, pi_values, D, *, zero, additive, hrep, conclusion):
    """Check one instance of equal_projection_pairs over Z_n -> Z_m.

    subtraction in differenceReps is modulo n; addition in the target is
    modulo m.  Nat subtraction in the conclusion is computed with truncation.
    """
    E = range(n)
    D = tuple(D)
    assert len(pi_values) == n
    pi = lambda x: pi_values[x]
    K = tuple(h for h in E if pi(h) == 0)

    def reps(h):
        return tuple((a, b) for a in D for b in D if (a - b) % n == h)

    T = tuple((a, b) for a in D for b in D if pi(a) == pi(b))
    counts = {h: len(reps(h)) for h in K if h != 0}
    actual_zero = pi(0) == 0
    actual_additive = all(
        pi((a + b) % n) == (pi(a) + pi(b)) % m for a in E for b in E
    )
    actual_hrep = all(c == 1 for c in counts.values())
    # Lean's Nat subtraction: max(x-y,0).
    rhs = max(len(D) + len(K) - 1, 0)
    actual_conclusion = len(T) == rhs

    assert actual_zero == zero, (name, "map_zero", actual_zero)
    assert actual_additive == additive, (name, "additivity", actual_additive)
    assert actual_hrep == hrep, (name, "hrep", actual_hrep, counts)
    assert actual_conclusion == conclusion, (name, "conclusion", len(T), rhs)

    print(f"{name}: D={D}, pi={pi_values}, K={K}")
    print(f"  map_zero={actual_zero}, additive={actual_additive}, hrep={actual_hrep}")
    print(f"  nonzero difference counts={counts}")
    print(f"  equal-projection pairs={len(T)}, natural-arithmetic RHS={rhs}, formula={actual_conclusion}")
    return counts


# Additive and zero-preserving, but the exact-representative premise is absent.
fibre_model(
    "delete exact nonzero-difference hypothesis",
    4, 2, (0, 1, 0, 1), (0, 1, 2, 3),
    zero=True, additive=True, hrep=False, conclusion=False,
)

# Keep map_zero and hrep, but delete additivity.
fibre_model(
    "delete additivity",
    4, 2, (0, 0, 1, 0), (1, 2),
    zero=True, additive=False, hrep=True, conclusion=False,
)

# With arbitrary functions, map_zero alone cannot be deleted.  This example
# deletes additivity too; over additive groups additivity already implies
# map_zero, so there is no independent additive-but-not-zero-preserving test.
fibre_model(
    "delete zero preservation (and additivity)",
    4, 2, (1, 1, 1, 1), (0, 1),
    zero=False, additive=False, hrep=True, conclusion=False,
)

# hrep is sufficient but NOT necessary: the aggregate is 2+0+0+2=4=|K|-1,
# and the second-moment formula holds even though no count equals 1.
counts = fibre_model(
    "pointwise hrep is stronger than necessary",
    10, 2, (0, 1, 0, 1, 0, 1, 0, 1, 0, 1), (0, 1, 2, 3),
    zero=True, additive=True, hrep=False, conclusion=True,
)
assert [counts[h] for h in (2, 4, 6, 8)] == [2, 0, 0, 2]
assert sum(counts.values()) == 4

print("All explicit finite-model assertions passed. No ATP/SZS claim.")
