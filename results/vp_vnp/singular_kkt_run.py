#!/usr/bin/env python3
"""Apply the complete exact copositivity test (singular_kkt.py) to the singular Grams of the
six-vertex certificates: 1,254 bordered-singular records from the double star and 123 from
shape 5. This is the gap both accepted submissions left to their own verifiers.

Formats are the ones the certificates use:
  double star: first 15 numbers per line are the upper triangle of the 5x5 Gram, rest ignored;
  shape 5:     16 map labels then the 15 upper-triangle entries.
"""
import sys, os, itertools
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from singular_kkt import copositive_exact

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
def P(rel):
    return os.path.join(ROOT, rel)

def gram_from_tri(tri):
    G = sp.zeros(5, 5); p = 0
    for i in range(5):
        for j in range(i, 5):
            G[i, j] = G[j, i] = tri[p]; p += 1
    return G

def run(path, skip_first=0):
    lines = [l for l in open(path) if l.strip()]
    seen = set(); bad = 0; rec = 0
    for ln in lines:
        z = [int(x) for x in ln.replace(",", " ").split()]
        tri = z[skip_first:skip_first + 15]
        if len(tri) < 15:
            continue
        G = gram_from_tri(tri)
        key = sp.srepr(G)
        if key in seen:
            continue
        seen.add(key); rec += 1
        ok, wit = copositive_exact(G)
        if not ok:
            bad += 1
            print("NEGATIVE CRITICAL VALUE:", G.tolist(), wit, flush=True)
        if rec % 50 == 0:
            print("  ... %d distinct Grams tested" % rec, flush=True)
    print("%s: %d lines, %d distinct Grams, negative critical values: %d"
          % (path, len(lines), rec, bad), flush=True)
    return bad

if __name__ == "__main__":
    total = 0
    total += run(P("results/vp_vnp/singular_grams/shape5.txt"), skip_first=16)
    total += run(P("results/vp_vnp/singular_grams/double_star.txt"), skip_first=0)
    print("TOTAL negative critical values:", total)
    print("PASS" if total == 0 else "FAIL")
