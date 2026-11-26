#!/usr/bin/env python3
"""Independent check of the involution fixed-point spectrum of the transitive group 24T7418.

Why this matters.  For a degree-n number field K with Galois closure L, Gal(L/Q) = G
acts on the n embeddings K -> C, and that action is the action of G on G/H with
H = Gal(L/K).  Complex conjugation is an element c in G with c^2 = 1 (c = 1 exactly
when K is totally real), and an embedding is real exactly when the induced
permutation of the n points fixes it.  Hence

    r1(K) = #Fix(c)  and c^2 = 1,

so every attainable signature r1 must be the number of fixed points of SOME involution
of the transitive group.  If the group has no involution with r fixed points, no field
with that Galois group has r real embeddings.

Input: the generators in lmfdb_24T7418.json, fetched from
  https://www.lmfdb.org/api/gps_transitive/?_format=json&label=24T7418
(LMFDB records the group as GAP's TransitiveGroup(24,7418); the record states
 order 4608 = 2^9*3^2, 80 conjugacy classes, imprimitive, solvable, abstract 4608.ek).

Output: the exact spectrum, cross-checked against LMFDB's own order and class count.
No floating point; no group-theory package; only the three permutations are used.
"""
import json, os, sys

N = 24

def perm_from_cycles(cycles):
    """GAP cycle notation, 1-indexed -> tuple p with p[i] = image of i (0-indexed)."""
    p = list(range(N))
    for cyc in cycles:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a - 1] = b - 1
    return tuple(p)

def mul(p, q):
    """(p*q)[i] = p[q[i]]: apply q first, then p."""
    return tuple(p[q[i]] for i in range(N))

def inverse(p):
    q = [0] * N
    for i in range(N):
        q[p[i]] = i
    return tuple(q)

def orbit(p, x=0):
    seen, cur = set(), x
    while cur not in seen:
        seen.add(cur)
        cur = p[cur]
    return seen

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    rec = json.load(open(os.path.join(here, 'lmfdb_24T7418.json')))['data'][0]
    gens = [perm_from_cycles(g) for g in rec['gens']]
    print(f"record: {rec['label']}  n={rec['n']}  order={rec['order']}  "
          f"classes={rec['num_conj_classes']}  primitive={rec['prim']}")

    ident = tuple(range(N))
    # closure of the generators
    elems = {ident}
    frontier = [ident]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = mul(g, x)
                if y not in elems:
                    elems.add(y)
                    new.append(y)
        frontier = new
    G = sorted(elems)
    print(f"computed |G| = {len(G)}   (record says {rec['order']})   "
          f"match={len(G) == rec['order']}")
    assert len(G) == rec['order']
    assert all(mul(g, inverse(g)) == ident for g in gens)

    # transitivity on the 24 points, and the orbit lengths of each generator
    om = {i for i in range(N)}
    reached, stack = {0}, [0]
    while stack:
        x = stack.pop()
        for g in gens:
            if g[x] not in reached:
                reached.add(g[x]); stack.append(g[x])
    print(f"transitive on {N} points: {len(reached) == N}")

    # element orders
    def order(p):
        k, q = 1, p
        while q != ident:
            q = mul(p, q); k += 1
        return k
    from collections import Counter
    orders = Counter(order(p) for p in G)
    print("element orders:", dict(sorted(orders.items())))

    # conjugacy classes (classes are small here; conjugate by generators only)
    def genus(p):
        cl, frontier = {p}, [p]
        while frontier:
            new = []
            for x in frontier:
                for g in gens:
                    y = mul(mul(g, x), inverse(g))
                    if y not in cl:
                        cl.add(y); new.append(y)
            frontier = new
        return cl
    classes, seen = [], set()
    for p in G:
        if p in seen:
            continue
        cl = genus(p)
        classes.append(cl)
        seen |= cl
    print(f"computed #conjugacy classes = {len(classes)}  "
          f"(record says {rec['num_conj_classes']})  match={len(classes) == rec['num_conj_classes']}")

    # the point: fixed-point counts of involutions
    inv = [p for p in G if order(p) == 2]
    spec = Counter(sum(1 for i in range(N) if p[i] == i) for p in inv)
    prints = sorted(spec)
    print(f"\ninvolutions: {len(inv)}")
    print("fixed-point counts of involutions, with multiplicities:")
    for f in prints:
        print(f"   fix = {f:2d}   elements = {spec[f]}")
    print(f"\nSPECTRUM = {prints}")
    missing = [r for r in range(0, N + 1) if r not in spec]
    print(f"even r with no involution: {[r for r in missing if r % 2 == 0]}")
    print(f"odd r with no involution:  {[r for r in missing if r % 2 == 1]}")
    print("identity (order 1) contributes fix = 24" )
    # sanity: all fixed-point counts of involutions are even, as they must be
    assert all(f % 2 == 0 for f in prints), "parity violation"
    print("\nVERDICT: r1 is confined to", sorted(set(prints) | {24}))
    return 0

if __name__ == '__main__':
    sys.exit(main())
