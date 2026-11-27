#!/usr/bin/env python3
"""Exact symmetry calculations for the depth-four tree in One Tree, Every Shape v2.

Vertices are reduced words on 0,1,2,3,4,5; 2*a and 2*a+1 are inverse
steps on axis a. No numerical invariant below is decided by a float.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import subprocess
from collections import deque
from fractions import Fraction
from pathlib import Path

F = Fraction
ALPHABET = tuple(range(6))


def axis(k: int) -> int:
    return k // 2


def words(depth: int) -> list[tuple[int, ...]]:
    out = [()]
    frontier = [()]
    for _ in range(depth):
        nxt = []
        for w in frontier:
            for k in ALPHABET:
                if not w or k != (w[-1] ^ 1):
                    nxt.append(w + (k,))
        out.extend(nxt)
        frontier = nxt
    return out


def boost(v: tuple[F, ...], k: int, c: F, s: F) -> tuple[F, ...]:
    """Act on a Minkowski vector by the signed boost encoded by letter k."""
    sign = -1 if k & 1 else 1
    a = axis(k) + 1
    out = list(v)
    out[0] = c*v[0] + sign*s*v[a]
    out[a] = sign*s*v[0] + c*v[a]
    return tuple(out)


def points(depth: int = 4, z: F = F(5)) -> dict[tuple[int, ...], tuple[F, ...]]:
    c, s = (z + 1/z)/2, (z - 1/z)/2
    origin = (F(1), F(0), F(0), F(0))
    ans = {}
    for w in words(depth):
        v = origin
        for k in reversed(w):
            v = boost(v, k, c, s)
        ans[w] = v
    return ans


def minkowski(x: tuple[F, ...], y: tuple[F, ...]) -> F:
    return -x[0]*y[0] + sum(a*b for a, b in zip(x[1:], y[1:]))


def mat_vec(R: tuple[tuple[int, ...], ...], v: tuple[F, ...]) -> tuple[F, ...]:
    """Extend an orthogonal spatial matrix trivially on the time coordinate."""
    return (v[0],) + tuple(F(sum(R[i][j]*v[j+1] for j in range(3))) for i in range(3))


def determinant3(R: tuple[tuple[int, ...], ...]) -> int:
    return (R[0][0]*(R[1][1]*R[2][2]-R[1][2]*R[2][1])
            - R[0][1]*(R[1][0]*R[2][2]-R[1][2]*R[2][0])
            + R[0][2]*(R[1][0]*R[2][1]-R[1][1]*R[2][0]))


def geometric_symmetries(P: dict[tuple[int, ...], tuple[F, ...]]):
    """Exhaust all O(3) maps allowed by the six neighbours of the root.

    A graph isometry fixes the unique centre, hence O. The first-level
    vectors positively spanning each axis are the words (0,), (2,), (4,).
    A candidate is retained only if it preserves their full Minkowski Gram
    system and then the entire exact point set.
    """
    root_children = [(k,) for k in ALPHABET]
    positives = [(0,), (2,), (4,)]
    V = set(P.values())
    E = {frozenset((P[w],P[w[:-1]])) for w in P if w}
    base_gram = [[minkowski(P[a], P[b]) for b in root_children] for a in root_children]
    candidates = []
    for perm in itertools.permutations(range(6)):
        if any(base_gram[i][j] != base_gram[perm[i]][perm[j]]
               for i in range(6) for j in range(6)):
            continue
        # Columns are the chosen images of the positive spatial coordinate axes.
        targets = [P[root_children[perm[2*a]]] for a in range(3)]
        length = P[positives[0]][1]
        assert length != 0 and all(v[0] == P[positives[0]][0] for v in targets)
        R = tuple(tuple(int(targets[j][i+1]/length) for j in range(3)) for i in range(3))
        assert all(mat_vec(R, P[(2*a,)]) == targets[a] for a in range(3))
        if (all(mat_vec(R, v) in V for v in V) and
                all(frozenset((mat_vec(R,P[w]),mat_vec(R,P[w[:-1]]))) in E for w in P if w)):
            colors_preserved = all(axis(perm[2*a]) == a for a in range(3))
            candidates.append({
                "neighbour_permutation": perm,
                "matrix": R,
                "det": determinant3(R),
                "axis_colors_preserved": colors_preserved,
            })
    return candidates


def eccentricities(depth: int) -> dict[int, int]:
    W = words(depth)
    index = {w:i for i,w in enumerate(W)}
    adj = [[] for _ in W]
    for w in W:
        if w:
            a, b = index[w], index[w[:-1]]
            adj[a].append(b); adj[b].append(a)
    ecc = {}
    for src in range(len(W)):
        dist = [-1]*len(W); dist[src] = 0; q = deque([src])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] < 0:
                    dist[v] = dist[u]+1; q.append(v)
        ecc[len(W[src])] = max(ecc.get(len(W[src]), 0), max(dist))
    return ecc


def expected_orders(depth: int) -> dict[str, int]:
    # Non-root internal levels 1,...,depth-1: 6*5**(j-1) vertices,
    # each contributing an independent S5 on its five child branches.
    uncolored = math.factorial(6) * math.factorial(5)**sum(6*5**(j-1) for j in range(1, depth))
    # At each non-root internal vertex there are two equal-colour inverse
    # pairs; at the root there are three. Their orders multiply in the
    # recursive semidirect products even though generators need not commute.
    colored = 2**(3*5**(depth-1)) if depth else 1
    return {"uncolored": uncolored, "axis_colored": colored}


def dreadnaut_input(depth: int, colored: bool = False) -> str:
    W = words(depth)
    index = {w:i for i,w in enumerate(W)}
    adj = [set() for _ in W]
    for w in W:
        if w:
            i,j = index[w],index[w[:-1]]
            adj[i].add(j); adj[j].add(i)
    n_original = len(W)
    if not colored:
        g = '\n'.join(f"{i}:{' '.join(map(str,sorted(a)))};" for i,a in enumerate(adj))
        return f"n={n_original} g\n{g}\nx\n"
    # Subdivide every edge and colour its new vertex by axis. Original
    # vertices form one additional colour class, so this encodes exactly
    # the automorphisms of the edge-coloured tree.
    edges = [(w,w[:-1]) for w in W if w]
    mid = {}
    by_color = [[] for _ in range(3)]
    for w,p in edges:
        mid[(w,p)] = n_original + len(mid)
        by_color[axis(w[-1])].append(mid[(w,p)])
    total = n_original + len(edges)
    adj = [set() for _ in range(total)]
    for w,p in edges:
        a,b,m = index[w],index[p],mid[(w,p)]
        adj[a].add(m); adj[m].add(a); adj[b].add(m); adj[m].add(b)
    # Relabel by colour cells: originals, axis 0 midpoints, axis 1, axis 2.
    order = list(range(n_original)) + [x for c in by_color for x in c]
    relabel = {old:i for i,old in enumerate(order)}
    g = '\n'.join(f"{relabel[i]}:{' '.join(map(str,sorted(relabel[j] for j in adj[i])))};" for i in order)
    bounds=[]; start=0
    for cell in [list(range(n_original))]+by_color:
        if cell: bounds.append(f"{start}:{start+len(cell)-1}"); start+=len(cell)
    return f"n={total} g\n{g}\nf=[{'|'.join(bounds)}]\nx\n"


def run_nauty(depth: int, colored: bool) -> list[str]:
    proc = subprocess.run(["dreadnaut"], input=dreadnaut_input(depth,colored), text=True,
                          capture_output=True, check=True, timeout=180)
    return [line.strip() for line in proc.stdout.splitlines()
            if "grpsize" in line or line.startswith("cpu time")]


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--nauty-depth",type=int,default=3,
                    help="largest depth checked independently with nauty; 0 skips")
    ap.add_argument("--output",type=Path,default=Path("results.json"))
    args=ap.parse_args()
    W=words(4)
    assert [len([w for w in W if len(w)<=d]) for d in range(5)] == [1,7,37,187,937]
    P=points()
    reverse: dict[tuple[F,...], tuple[int,...]] = {}
    collisions=[]
    for w,v in P.items():
        if v in reverse: collisions.append([reverse[v],w])
        reverse[v]=w
    assert not collisions
    assert all(v[0] > 0 and minkowski(v,v) == -1 for v in P.values())
    edge_inner_products = {minkowski(P[w],P[w[:-1]]) for w in W if w}
    assert edge_inner_products == {F(-13,5)}
    candidates=geometric_symmetries(P)
    orders = expected_orders(4)
    summary={
        "definition": "reduced words of length <=4 in F_3; adjacency appends/deletes one letter",
        "z": 5,
        "boost_cosh": "13/5",
        "boost_sinh": "12/5",
        "level_sizes": [6*5**(j-1) if j else 1 for j in range(5)],
        "cumulative_sizes": [1,7,37,187,937],
        "edges": len(W)-1,
        "exact_point_count": len(reverse),
        "exact_point_collisions": len(collisions),
        "points_on_unit_hyperboloid": len(P),
        "edge_minkowski_inner_products": [str(x) for x in sorted(edge_inner_products)],
        "eccentricity_by_level": eccentricities(4),
        "automorphism_orders": {k:str(v) for k,v in orders.items()},
        "automorphism_order_digits": {k:len(str(v)) for k,v in orders.items()},
        "geometric_full_O3_order": len(candidates),
        "geometric_axis_color_preserving_order": sum(c["axis_colors_preserved"] for c in candidates),
        "geometric_orientation_preserving_order": sum(c["det"]==1 for c in candidates),
        "geometric_orientation_and_axis_color_preserving_order": sum(c["det"]==1 and c["axis_colors_preserved"] for c in candidates),
        "geometric_group": "C2 wr S3 = C2 x S4, SmallGroup [48,48], transitive action 6T11",
        "geometric_axis_color_preserving_group": "C2^3 (spatial sign flips)",
        "geometric_proper_group": "S4 (signed permutation matrices of determinant +1)",
        "index_uncolored_over_geometric": str(orders["uncolored"]//len(candidates)),
        "index_colored_over_color_geometric": str(orders["axis_colored"]//sum(c["axis_colors_preserved"] for c in candidates)),
        "nauty": {},
    }
    # Exhausting 6! neighbour maps proves these are all candidates. Each one
    # is also checked on all 937 rational points.
    assert len(candidates)==48
    assert sum(c["axis_colors_preserved"] for c in candidates)==8
    assert sum(c["det"]==1 for c in candidates)==24
    assert sum(c["det"]==1 and c["axis_colors_preserved"] for c in candidates)==4
    for d in range(1,args.nauty_depth+1):
        for colored in [False,True]:
            key=f"depth_{d}_{'axis_colored' if colored else 'uncolored'}"
            summary["nauty"][key]={"lines":run_nauty(d,colored),"expected_exact_order":str(expected_orders(d)["axis_colored" if colored else "uncolored"])}
    args.output.write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps(summary,indent=2))

if __name__ == "__main__":
    main()
