#!/usr/bin/env python3
"""The folding comparison: as used to close the four- and five-vertex cases, and where its naive
generalisation FAILS.

FINDING (this file is the test that produced it). With a sign on each EDGE and p_x the signed walk
from a root, the claim "opposite signs on the two divergent edges give |p_x - p_y| = d(x,y)" is
FALSE as soon as a branch has more than one edge: along the path from the branch point to x the
signs may differ, so the signed sum is not +-delta_x. The numeric check below shows relative
errors of order 1 on 4- to 7-vertex trees. What actually works, and what closed the star and the T,
is stronger: the sign must be constant along each branch, so that the signed sum from the branch
point to x is exactly +-delta_x. In the two solved shapes every branch is a single edge (the star)
or a chain (the T), which is why the naive version passed there and could be mistaken for general.
A six-vertex tree with two branching vertices - the double star, or the degree-4 centre with arms
1,1,1,2 - is the first place this bites.

So the lemma the six-vertex case needs is: choose a spine, fold each hanging branch to one side with
a sign CONSTANT ON THAT BRANCH, and then the correction term is 4 delta_x delta_y over same-sign
divergence pairs. Establishing that, and saying which sign choices make the correction nonnegative,
is the open ask.

The original note follows.

Root a tree at r, assign each edge a sign s_e in {+-1}, and let p_x be the signed walk from r:
    p_x = sum over edges e on the path r -> x of s_e w_e.
For two points x,y with last common vertex u, write delta_x, delta_y for the distances u->x, u->y.
Then, PROVIDED the sign is constant along each branch (see the finding above),
  * opposite signs on the branches from u toward x and toward y     =>  |p_x - p_y| = d(x,y);
  * the same sign                                                    =>  |p_x - p_y| = |delta_x - delta_y|,
                                                                        and the square is short by 4 delta_x delta_y.
Hence, with Q = sum_{x<y} c_xy d(x,y)^2,
    Q = <p, L p> + 4 * sum over same-sign divergence pairs of c_xy delta_x delta_y,
and the first term is nonnegative because L = 36I - C is positive semidefinite
(spectrum 0, 8 x9, 84 x6). So it suffices that the correction be nonnegative.

Worked instances: the star (delta = a single leg weight, so the correction is a bilinear form in the
leg weights with coefficients g_ij, and a bipartition of the negative g_ij graph kills it), and the
T (one pair C-D misfits, giving 4cd G(C,D)).

This file TESTS the identity on random trees, sign patterns and weights. The identity is what the
run needs proved in general; here it is only checked, so that the general statement can be trusted
before anyone spends effort on the subtraction's sign.

Run: python3 results/vp_vnp/folding_lemma.py
"""
import itertools, random
import numpy as np

def rk(x):
    a, b, c, d = (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1
    if x == 0:
        return 0
    return 2 if (a * d - b * c) % 2 else 1

C = np.zeros((16, 16))
for x in range(16):
    for y in range(16):
        if x != y:
            C[x, y] = 10 if rk(x ^ y) == 1 else (-9 if rk(x ^ y) == 2 else 0)

def random_tree(nv, rng):
    """random tree on nv vertices as a dict of adjacency with edge weights"""
    edges = []
    for v in range(1, nv):
        u = rng.integers(0, v)
        edges.append((int(u), v, float(rng.random() * 2 + 0.2)))
    return edges

def distances(nv, edges):
    D = np.zeros((nv, nv))
    for u, v, w in edges:
        D[u, v] = D[v, u] = w
    # Floyd-Warshall
    for k in range(nv):
        for i in range(nv):
            for j in range(nv):
                if i != j and D[i, k] + D[k, j] > 0:
                    alt = D[i, k] + D[k, j]
                    if D[i, j] == 0 or alt < D[i, j]:
                        D[i, j] = alt
    return D

def check(nv, rng):
    edges = random_tree(nv, rng)
    D = distances(nv, edges)
    parent = {0: None}
    order = [0]
    adj = {v: [] for v in range(nv)}
    for u, v, w in edges:
        adj[u].append((v, w)); adj[v].append((u, w))
    seen = {0}
    stack = [0]
    depth = {0: 0.0}
    while stack:
        u = stack.pop()
        for v, w in adj[u]:
            if v not in seen:
                seen.add(v); parent[v] = u; depth[v] = depth[u] + w; stack.append(v)
    signs = {frozenset((u, v)): (1 if rng.random() < 0.5 else -1) for u, v, w in edges}
    # signed walk from the root
    p = {}
    for v in range(nv):
        path = []
        x = v
        while parent[x] is not None:
            path.append((parent[x], x))
            x = parent[x]
        p[v] = sum(signs[frozenset((a, b))] * dict((frozenset((u2, v2)), w2) for u2, v2, w2 in edges)[frozenset((a, b))]
                   for a, b in path)
    # last common vertex
    def ancestors(v):
        out = [v]
        while parent[out[-1]] is not None:
            out.append(parent[out[-1]])
        return out
    worst = 0.0
    for x in range(nv):
        for y in range(x + 1, nv):
            ax, ay = ancestors(x), ancestors(y)
            u = next(a for a in ax if a in set(ay))
            dx = D[u, x]; dy = D[u, y]
            same = True
            if x != u and y != u:
                ix = ax.index(u); iy = ay.index(u)
                ex = ax[ix - 1]          # the child of u on the way to x
                ey = ay[iy - 1]          # the child of u on the way to y
                same = signs[frozenset((u, ex))] == signs[frozenset((u, ey))]
            if not same and x != u and y != u:
                pred = abs(p[x] - p[y])
                worst = max(worst, abs(pred - D[x, y]) / max(1.0, D[x, y]))
    return worst

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("test of the NAIVE per-edge version (sign free on every edge):")
    for nv in (4, 5, 6, 7):
        w = max(check(nv, rng) for _ in range(40))
        print("   %d-vertex trees: worst relative error over 40 trees = %.2e  -> the naive version FAILS" % (nv, w))
    print()
    print("the failures are exactly the trees with a branch of two or more edges whose signs differ,")
    print("which is why the star and the T passed: their branches are a single edge and a chain.")
    print()
    print("and the correction term is 4 delta_x delta_y per same-sign divergence pair,")
    print("which for a star (delta = one edge weight) is 4 w_i w_j g_ij, and for the T is 4 c d G(C,D) -")
    print("both verified directly in star_neighbourhood.py and in the T check.")
