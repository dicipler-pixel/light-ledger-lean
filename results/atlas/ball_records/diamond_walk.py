#!/usr/bin/env python3
"""Exact random-walk calculations on the lattice diamonds in POINCARE-DIAMOND-01 T6.

No floating-point arithmetic is used for a reported result.  D_n is
{(x,y) in Z^2 : |x|+|y| <= n}; the rim is |x|+|y|=n.  'holding' tries
all four compass directions with probability 1/4 and stays at the old
vertex if the move leaves D_n.  'simple' chooses uniformly among the
lattice neighbours that remain in D_n.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import product

import sympy as sp

DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def vertices(n):
    return [(x, y) for x in range(-n, n + 1)
            for y in range(-n, n + 1) if abs(x) + abs(y) <= n]


def check_t6_reach(n):
    """Reproduce the exact integer construction in diamond_tests.py T6."""
    reached = {(0, 0)}
    frontier = {(0, 0)}
    for _ in range(n):
        frontier = {(x+dx, y+dy) for x, y in frontier for dx, dy in DIRS} | frontier
        reached |= frontier
    assert reached == set(vertices(n))
    return len(reached)


def orbit(v):
    """D4 orbit representative (also valid for the vertex set of D_n)."""
    x, y = abs(v[0]), abs(v[1])
    return (max(x, y), min(x, y))


def nxt(v, d, n, convention):
    w = (v[0] + d[0], v[1] + d[1])
    inside = abs(w[0]) + abs(w[1]) <= n
    if convention == "holding":
        return w if inside else v
    raise ValueError("simple transitions are enumerated separately")


def hitting_orbits(n, convention="holding"):
    """Return all D4-orbit hitting times and the exact centre time.

    For 'simple', the outgoing degrees are the numbers of neighbours
    inside D_n.  The rim itself is absorbing.
    """
    V = vertices(n)
    reps = sorted({orbit(v) for v in V})
    interior = [r for r in reps if sum(r) < n]
    pos = {r: i for i, r in enumerate(interior)}
    k = len(interior)
    A = sp.zeros(k)
    b = sp.ones(k, 1)
    for r in interior:
        i = pos[r]
        A[i, i] = 1
        if convention == "holding":
            ws = [nxt(r, d, n, convention) for d in DIRS]
        elif convention == "simple":
            ws = [(r[0]+dx, r[1]+dy) for dx, dy in DIRS
                  if abs(r[0]+dx) + abs(r[1]+dy) <= n]
        else:
            raise ValueError(convention)
        prob = Fraction(1, len(ws))
        for w in ws:
            if sum(map(abs, w)) == n:  # absorbing rim: h(w)=0
                continue
            j = pos[orbit(w)]
            A[i, j] -= sp.Rational(prob.numerator, prob.denominator)
    h = A.LUsolve(b)
    # Independently substitute the solution into every full-vertex equation,
    # not just the orbit-representative equations used for the solve.
    val = {r: h[pos[r], 0] for r in interior}
    for v in V:
        if abs(v[0]) + abs(v[1]) == n:
            continue
        if convention == "holding":
            ws = [nxt(v, d, n, convention) for d in DIRS]
        else:
            ws = [(v[0]+dx, v[1]+dy) for dx, dy in DIRS
                  if abs(v[0]+dx) + abs(v[1]+dy) <= n]
        rhs = 1 + sum((Fraction(0) if abs(w[0])+abs(w[1]) == n else val[orbit(w)])
                      for w in ws) / len(ws)
        assert rhs == val[orbit(v)], (n, convention, v, rhs, val[orbit(v)])
    centre = 0 if n == 0 else val[(0, 0)]
    return val, centre


def transforms(v):
    x, y = v
    # All eight symmetries of the square grid diamond.
    return ((x, y), (x, -y), (-x, y), (-x, -y),
            (y, x), (y, -x), (-y, x), (-y, -x))


def cover_times_2(convention):
    """Exact cover times for D_2, using D4 canonicalisation of visited sets.

    State is (S,v): S is the visited set and v in S the current vertex.
    Let C(S,v) be expected remaining time to visit every vertex.  For each
    canonical S, all C(S,v) are solved simultaneously.  Transitions to a
    new vertex only involve a strictly larger S, already solved.  Symmetry
    is used by transporting (S,v) to a canonical pair, never by averaging
    individual visited sets or probabilities.
    """
    n = 2
    V = sorted(vertices(n))
    index = {v: i for i, v in enumerate(V)}
    m = len(V)
    neighbours = {}
    for v in V:
        ws = [(v[0]+dx, v[1]+dy) for dx, dy in DIRS
              if abs(v[0]+dx)+abs(v[1]+dy) <= n]
        if convention == "holding":
            ws += [v] * (4-len(ws))
        elif convention != "simple":
            raise ValueError(convention)
        neighbours[v] = ws

    def transport_mask(mask, t):
        out = 0
        for i, v in enumerate(V):
            if mask >> i & 1:
                out |= 1 << index[transforms(v)[t]]
        return out

    mask_cache = {}
    def canon_mask(mask):
        if mask not in mask_cache:
            images = [transport_mask(mask, t) for t in range(8)]
            mask_cache[mask] = (min(images), images.index(min(images)))
        return mask_cache[mask]

    all_masks = list(range(1, 1 << m))
    canonical = sorted({canon_mask(mask)[0] for mask in all_masks},
                       key=lambda s: (s.bit_count(), s), reverse=True)
    answer = {}
    checks = 0
    for number, mask in enumerate(canonical, 1):
        S = [V[i] for i in range(m) if mask >> i & 1]
        if len(S) == m:
            answer[mask] = {v: Fraction(0) for v in S}
            continue
        k = len(S)
        loc = {v: j for j, v in enumerate(S)}
        A = sp.eye(k)
        rhs = sp.zeros(k, 1)
        for v in S:
            i = loc[v]
            prob = Fraction(1, len(neighbours[v]))
            rhs[i] = 1
            for w in neighbours[v]:
                if w in loc:
                    A[i, loc[w]] -= sp.Rational(prob.numerator, prob.denominator)
                else:
                    child = mask | (1 << index[w])
                    base, t = canon_mask(child)
                    wt = transforms(w)[t]
                    # Larger masks precede mask in the descending order.
                    rhs[i] += sp.Rational(prob.numerator, prob.denominator) * \
                        sp.Rational(answer[base][wt].numerator,
                                    answer[base][wt].denominator)
        sol = A.LUsolve(rhs)
        answer[mask] = {v: Fraction(sol[loc[v], 0].p, sol[loc[v], 0].q)
                        for v in S}
        # Check every canonical-state first-step equation after the solve.
        for v in S:
            expected = 1 + sum(answer[mask][w] if w in loc else
                               answer[canon_mask(mask | (1 << index[w]))[0]]
                               [transforms(w)[canon_mask(mask | (1 << index[w]))[1]]]
                               for w in neighbours[v]) / len(neighbours[v])
            assert expected == answer[mask][v]
            checks += 1
    origin = index[(0, 0)]
    start_mask = canon_mask(1 << origin)[0]
    centre = answer[start_mask][(0, 0)]
    print(f"cover {convention}: {len(canonical)} canonical visited sets; "
          f"{checks} exact state equations checked")
    return centre, answer


def cover_by_inclusion_exclusion(n, convention):
    """Independent cover algorithm: E max_w T_w by inclusion-exclusion.

    For every nonempty target set A not containing the origin, compute
    the hitting time h_A(origin) from its own absorbing linear system.
    Since the full cover time is max_{w != origin} T_w and the hitting
    time of A is min_{w in A} T_w, the cover expectation is the signed
    sum of h_A(origin), with sign (-1)^(|A|+1).
    """
    V = sorted(vertices(n))
    index = {v: i for i, v in enumerate(V)}
    m = len(V)
    origin = (0, 0)
    neighbours = {}
    for v in V:
        ws = [(v[0]+dx, v[1]+dy) for dx, dy in DIRS
              if abs(v[0]+dx)+abs(v[1]+dy) <= n]
        if convention == "holding":
            ws += [v] * (4-len(ws))
        elif convention != "simple":
            raise ValueError(convention)
        neighbours[v] = ws

    def transport_mask(mask, t):
        out = 0
        for i, v in enumerate(V):
            if mask >> i & 1:
                out |= 1 << index[transforms(v)[t]]
        return out

    cache = {}
    def canonical(mask):
        if mask not in cache:
            images = [transport_mask(mask, t) for t in range(8)]
            cache[mask] = (min(images), images.index(min(images)))
        return cache[mask]

    origin_bit = 1 << index[origin]
    masks = [mask for mask in range(1, 1 << m) if not mask & origin_bit]
    systems = sorted({canonical(mask)[0] for mask in masks})
    h = {}
    for mask in systems:
        outside = [v for v in V if not mask >> index[v] & 1]
        loc = {v: j for j, v in enumerate(outside)}
        k = len(outside)
        A = sp.eye(k)
        for v in outside:
            prob = Fraction(1, len(neighbours[v]))
            for w in neighbours[v]:
                if w in loc:
                    A[loc[v], loc[w]] -= sp.Rational(prob.numerator, prob.denominator)
        sol = A.LUsolve(sp.ones(k, 1))
        h[mask] = {v: Fraction(sol[loc[v], 0].p, sol[loc[v], 0].q) for v in outside}
    total = Fraction(0)
    for mask in masks:
        base, t = canonical(mask)
        assert transforms(origin)[t] == origin
        term = h[base][origin]
        total += term if mask.bit_count() % 2 else -term
    print(f"inclusion-exclusion {convention}: {len(masks)} target sets, "
          f"{len(systems)} distinct exact linear systems")
    return total


def star_cover(m, convention):
    """Independent closed form for D_1, the star with m=4 leaves."""
    # K=m*H_m. Before the last new leaf every trial costs 2 (simple) or
    # 5 (holding: mean 4 leaf attempts plus the initial centre step).
    K = m * sum((Fraction(1, j) for j in range(1, m+1)), Fraction(0))
    return 2*K-1 if convention == "simple" else 5*K-4


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=12)
    ap.add_argument("--cover", action="store_true")
    ap.add_argument("--verify-cover", action="store_true")
    args = ap.parse_args()
    for n in range(1, args.nmax+1):
        cells = check_t6_reach(n)
        av, a = hitting_orbits(n, "holding")
        bv, b = hitting_orbits(n, "simple")
        assert av == bv
        print(f"rim n={n:2d}: {a} = {float(a):.12f}; vertices={cells}")
    if args.cover or args.verify_cover:
        simple, _ = cover_times_2("simple")
        holding, _ = cover_times_2("holding")
        print("cover D_1 simple:", star_cover(4, "simple"))
        print("cover D_1 holding:", star_cover(4, "holding"))
        print("cover D_2 simple:", simple, "=", float(simple))
        print("cover D_2 holding:", holding, "=", float(holding))
    if args.verify_cover:
        for convention, expected in (("simple", simple), ("holding", holding)):
            small = cover_by_inclusion_exclusion(1, convention)
            assert small == star_cover(4, convention), (convention, small)
            actual = cover_by_inclusion_exclusion(2, convention)
            assert actual == expected, (convention, actual, expected)
            print(f"independent cover check passed: D_1 and D_2 {convention}")


if __name__ == "__main__":
    main()
