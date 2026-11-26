#!/usr/bin/env python3
"""Check the structural half of a swarm submission (swarm smwxhx57t, member m6, direction d5):
the matching lemma, the residual classification over all tree shapes with at most 6 vertices,
and the claim that K_{1,5} needs 8 negative pairs before it becomes a residual.

Everything here is exact and finite; nothing is sampled.

DEFINITIONS (the folding theorem's, from the paper's 5.3).
For a tree with edge set E, |E| = k, rooted: edge e has split S_e = the points below e. Two edges
are NESTED when one split contains the other, DISJOINT otherwise. A signing is s: E -> {+-1}.
A pair {e,f} is ACTIVE for s iff (nested and s_e != s_f) or (disjoint and s_e == s_f).
Given a set N of edge pairs ("the negative pairs"), 
  N is SATISFIABLE          iff some signing makes no member of N active;
  N is MATCHING-ACTIVATABLE iff some signing makes the active members of N a matching
                              (no two share an edge);
  N is a RESIDUAL           otherwise.
Satisfiable => Q >= 0 (folding). Matching-activatable => Q >= 0 (matching lemma, which needs the
sharp negative two-cut bound |G| <= (3/4)sqrt(Phi Phi')). Residual => this method says nothing.

Run: python3 results/vp_vnp/verify_matching_lemma.py
"""
import itertools
from fractions import Fraction
from itertools import combinations

N16 = 16

def bits(x):
    return (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1

def rk(x):
    a, b, c, d = bits(x)
    if x == 0:
        return 0
    return 2 if (a * d + b * c) % 2 else 1

C = [[0] * N16 for _ in range(N16)]
for x in range(N16):
    for y in range(N16):
        if x != y:
            C[x][y] = 10 if rk(x ^ y) == 1 else -9

def Phi(S):
    comp = [y for y in range(N16) if y not in S]
    n2 = sum(1 for x in S for y in comp if rk(x ^ y) == 2)
    m = len(S)
    return 10 * m * (16 - m) - 19 * n2

def Psi(A, B):
    return sum(C[x][y] for x in A for y in B)

out = []
def say(s):
    out.append(s); print(s)

# ---------------------------------------------------------------- 1. the patterns
def prufer_trees(n):
    """All labelled trees on n vertices, as lists of edges (0-indexed)."""
    if n == 2:
        yield [(0, 1)]
        return
    for seq in itertools.product(range(n), repeat=n - 2):
        deg = [1] * n
        for v in seq:
            deg[v] += 1
        edges = []
        cur = list(seq)
        for v in cur:
            leaf = min(u for u in range(n) if deg[u] == 1 and u != v or (deg[u] == 1 and u == v))
            # standard Pruefer reconstruction: pick the smallest leaf
            leaf = min(u for u in range(n) if deg[u] == 1)
            edges.append((leaf, v))
            deg[leaf] -= 1
            deg[v] -= 1
        u, w = [i for i in range(n) if deg[i] == 1]
        edges.append((u, w))
        yield edges

def pattern(n, edges, root):
    """The nested/disjoint relation matrix of the k edge splits, for this rooting."""
    adj = {i: [] for i in range(n)}
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    par = {root: None}
    order = [root]
    while order:
        v = order.pop()
        for w in adj[v]:
            if w not in par:
                par[w] = v
                order.append(w)
    below = {}
    for e, (a, b) in enumerate(edges):
        child = a if par[a] == b else b
        stack, pts = [child], set()
        while stack:
            v = stack.pop(); pts.add(v)
            for w in adj[v]:
                if w != par[v]:
                    stack.append(w)
        below[e] = frozenset(pts)
    k = len(edges)
    rel = [[None] * k for _ in range(k)]
    for e in range(k):
        for f in range(e + 1, k):
            if below[e] < below[f] or below[f] < below[e]:
                rel[e][f] = rel[f][e] = "nested"
            else:
                rel[e][f] = rel[f][e] = "disjoint"
    return rel

patterns = {}
for n in range(2, 7):
    for edges in prufer_trees(n):
        degs = sorted(sum(1 for e in edges if v in e) for v in range(n))
        for root in range(n):
            rel = pattern(n, edges, root)
            k = len(edges)
            key = tuple(tuple(rel[i][j] for j in range(k)) for i in range(k))
            patterns.setdefault((n, key), degs)
say(f"1. distinct nested/disjoint patterns over all labelled trees with 2..6 vertices and all "
    f"rootings: {len(patterns)}")

# ------------------------------------------------- 2. classify every negative set per pattern
def classify(rel):
    k = len(rel)
    pairs = [(e, f) for e in range(k) for f in range(e + 1, k)]
    signings = list(itertools.product([1, -1], repeat=k))
    def active(s):
        return frozenset(i for i, (e, f) in enumerate(pairs)
                         if (rel[e][f] == "nested" and s[e] != s[f])
                         or (rel[e][f] == "disjoint" and s[e] == s[f]))
    A = [active(s) for s in signings]
    def is_matching(S):
        used = set()
        for i in S:
            e, f = pairs[i]
            if e in used or f in used:
                return False
            used.add(e); used.add(f)
        return True
    satisfiable = [False] * (1 << len(pairs))
    matching = [False] * (1 << len(pairs))
    for mask in range(1 << len(pairs)):
        S = frozenset(i for i in range(len(pairs)) if (mask >> i) & 1)
        satisfiable[mask] = any(not (a & S) for a in A)
        matching[mask] = any(is_matching(a & S) for a in A)
    residuals = [mask for mask in range(1 << len(pairs))
                 if not satisfiable[mask] and not matching[mask]]
    return pairs, residuals

shape_names = {
    (2, (1, 1)): "P2 (edge)",
    (3, (1, 1, 2)): "P3",
    (4, (1, 1, 2, 2)): "P4",
    (4, (1, 1, 1, 3)): "K_{1,3}",
    (5, (1, 1, 2, 2, 2)): "P5",
    (5, (1, 1, 1, 2, 3)): "arms(1,1,2) = T",
    (5, (1, 1, 1, 1, 4)): "K_{1,4}",
    (6, (1, 1, 2, 2, 2, 2)): "P6",
    (6, (1, 1, 1, 2, 2, 3)): "arms(1,1,1,2)",
    (6, (1, 1, 1, 1, 3, 3)): "arms(1,1,3)",
    (6, (1, 1, 1, 1, 1, 5)): "K_{1,5}",
    (6, (1, 1, 1, 2, 2, 2)): "double star",
    (6, (1, 1, 1, 1, 2, 4)): "arms(1,1,2,2)",
}
say("\n2. residuals by shape (a residual is a negative set this method cannot close):")
by_shape = {}
for (n, key), degs in sorted(patterns.items()):
    rel = [list(row) for row in key]
    k = len(rel)
    pairs, residuals = classify(rel)
    name = shape_names.get((n, tuple(degs)), f"n={n} degs={tuple(degs)}")
    by_shape.setdefault(name, []).append((k, residuals))
    mins = min((bin(m).count('1') for m in residuals), default=None)
    say(f"   {name:22s} k={k}: {len(residuals):4d} residuals over {1 << (k*(k-1)//2)} negative sets"
        + (f", smallest has {mins} pairs" if mins is not None else ""))

# ------------------------------------- 3. per shape, over all its rootings, count residuals
say("\n3. per shape, summed over every rooting:")
for name in sorted(set(by_shape)):
    tot = sum(len(r) for _, r in by_shape[name])
    mins = [min((bin(m).count('1') for m in r), default=None) for _, r in by_shape[name]]
    mins = [m for m in mins if m is not None]
    say(f"   {name:22s} residuals over all rootings: {tot:6d}"
        + (f", smallest {min(mins)}" if mins else "  -> ZERO, closed by folding + matching alone"))

# --------------------------------- 4. K_{1,5}: what does a residual need?
k = 5
rel = [["disjoint"] * k for _ in range(k)]
pairs, residuals = classify(rel)
sizes = sorted({bin(m).count('1') for m in residuals})
say(f"\n4. K_{1,5} (all five splits pairwise disjoint): {len(residuals)} residual negative sets "
    f"out of {1 << 10}, residual sizes present: {sizes}, minimum {min(sizes)}")
hist = {}
for m in residuals:
    hist[bin(m).count('1')] = hist.get(bin(m).count('1'), 0) + 1
say(f"   residuals by size: {dict(sorted(hist.items()))}")
say(f"   => a K_{{1,5}} residual needs at least {min(sizes)} negative pairs; if no placement has 8 "
    f"negative pairs, no residual is realizable and the shape closes")

# ------------------------------------------------- 5. m6's witness for arms(1,1,1,2)
say("\n5. m6's witness for arms(1,1,1,2):")
blocks = {"a": {12, 14, 15}, "b": {5, 7, 11}, "c": {9}, "x": {0, 1}, "y": {2}}
used = set().union(*blocks.values())
rest = set(range(16)) - used
say(f"   blocks a,b,c,x,y = {[sorted(blocks[t]) for t in 'abcxy']}, rest = {sorted(rest)} "
    f"({len(rest)} points, "
    f"{'nonempty' if rest else 'EMPTY'}; m6 printed it as {{3,4,6,8,10,13,15}}, which overlaps the "
    f"a-block at 15)")
names = "abcxy"
G = {}
for i, s in enumerate(names):
    for t in names[i + 1:]:
        G[s, t] = Psi(blocks[s], blocks[t])
diag = {s: Phi(blocks[s]) for s in names}
say(f"   Phi = {[diag[s] for s in names]}   (m6 says (48, 86, 36, 48, 36))")
M = [[diag[s] if s == t else G[(s, t) if (s, t) in G else (t, s)] for t in names]
     for s in names]
say("   Gram =")
for row in M:
    say("     " + str([int(v) for v in row]))
neg = [(s, t) for i, s in enumerate(names) for t in names[i + 1:] if G[s, t] < 0]
say(f"   negative pairs: {neg}  ({len(neg)} of 10)")
# ------------------------- 6. residuals that are REALIZABLE, for the two shapes that stay open
say("\n6. realizable residuals for the two shapes on which the matching lemma fails (block sets")
say("   found by search and then verified exactly here; the intermediate vertex is nonempty, so")
say("   the splits are strictly nested and the tree does not collapse to five vertices):")

def check_shape(label, rel, splits, names):
    k = len(splits)
    pairs = [(e, f) for e in range(k) for f in range(e + 1, k)]
    G = [[0] * k for _ in range(k)]
    for e in range(k):
        G[e][e] = Phi(splits[e])
    for e in range(k):
        for f in range(e + 1, k):
            if rel[e][f] == "disjoint":
                v = Psi(splits[e], splits[f])
            else:
                inner, outer = ((splits[e], splits[f]) if splits[e] < splits[f]
                                else (splits[f], splits[e]))
                v = Phi(inner) - Psi(inner, outer - inner)
            G[e][f] = G[f][e] = v
    neg = frozenset(i for i, (e, f) in enumerate(pairs) if G[e][f] < 0)
    _, residuals = classify([list(r) for r in rel])
    is_res = any(frozenset(i for i in range(len(pairs)) if (m >> i) & 1) <= neg for m in residuals)
    say(f"   {label}:")
    say(f"     split sets {[sorted(x) for x in splits]}")
    say(f"     Phi = {[int(G[e][e]) for e in range(k)]}")
    say(f"     negative pairs: {[(names[e], names[f]) for i, (e, f) in enumerate(pairs) if i in neg]}"
        f"  ({len(neg)} of {len(pairs)})")
    say(f"     contains a residual: {is_res};  is itself residual: {neg in [frozenset(i for i in range(len(pairs)) if (m >> i) & 1) for m in residuals]}")
    return is_res

# arms(1,1,1,2) rooted at the centre: {a},{b},{c},{x,y},{y} with {y} strictly inside {x,y}
rel_a = [["-"] * 5 for _ in range(5)]
for e in range(5):
    for f in range(e + 1, 5):
        rel_a[e][f] = rel_a[f][e] = "nested" if {e, f} == {3, 4} else "disjoint"
ok_a = check_shape("arms(1,1,1,2)", rel_a,
                   [{5, 6, 7}, {3, 11, 14}, {13}, {0, 8, 10}, {0}], "abcxy")
# arms(1,2,2) rooted at the centre: {a},{2,3},{3},{4,5},{5}
rel_b = [["-"] * 5 for _ in range(5)]
for e in range(5):
    for f in range(e + 1, 5):
        rel_b[e][f] = rel_b[f][e] = "nested" if (e, f) in {(1, 2), (3, 4)} else "disjoint"
ok_b = check_shape("arms(1,2,2)", rel_b,
                   [{5, 8, 9, 11, 13}, {4, 6, 14}, {14}, {0, 2, 3}, {0, 3}], "aUbUcVW"[:5])
say(f"   => both open shapes have a strictly-nested placement whose negative set is residual: "
    f"{ok_a and ok_b}")

open("results/vp_vnp/verify_matching_lemma.out", "w").write("\n".join(out) + "\n")
