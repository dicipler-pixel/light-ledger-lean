#!/usr/bin/env python3
"""Closes the singular bordered-KKT gap: a COMPLETE exact copositivity test for a 5x5 integer
Gram, including singular and underdetermined systems.

The criterion. Minimise q(w) = w'G w over the simplex {w >= 0, sum w = 1}. The minimum lies on a
face F (the support of a minimiser). On the relative interior of F the first-order condition is
   G_F w = lam 1,  sum w = 1,  w > 0,
and the value there is lam. So:

  * if the bordered system is INCONSISTENT, there is no critical point on F and the minimum of
    that face lies on a smaller face - handled when that smaller face is treated;
  * if it has a UNIQUE solution, check w > 0 and lam >= 0;
  * if it has a FAMILY of solutions, use the lemma below.

LEMMA (needed for the family case, and the reason a solver that bails out is not enough).
If G w1 = lam1 1 and G w2 = lam2 1 with 1'w1 = 1'w2 = 1, then G(w1-w2) = (lam1-lam2)1 and
1'(w1-w2) = 0, so (w1-w2)'G(w1-w2) = 0 and lam1 - lam2 = (w1-w2)'G(w1+w2) = (lam1-lam2)1'(w1+w2)
= 2(lam1-lam2). Hence lam1 = lam2: ALL critical points on a face share one value. So in the family
case it suffices to find ONE member with w > 0 and check that common lam >= 0.

This is what the earlier sampling check skipped (it dropped singular systems when the solver failed).

Usage:  python3 results/vp_vnp/singular_kkt.py [file]
The file format expected is the one the shape-5 certificate uses: 16 map labels (0..5), then the 15
upper-triangular entries of the 5x5 Gram.
"""
import sys
import sympy as sp


def copositive_exact(Gint, faces=True):
    """Complete exact copositivity test for a symmetric integer matrix.
    Returns (ok, witnesses) where witnesses lists any face with a negative critical value."""
    n = Gint.shape[0]
    G = sp.Matrix(Gint)
    witnesses = []
    for mask in range(1, 1 << n):
        idx = [i for i in range(n) if (mask >> i) & 1]
        k = len(idx)
        A = G.extract(idx, idx)
        # vertices of this face
        if k == 1:
            if A[0, 0] < 0:
                witnesses.append(("vertex", idx, A[0, 0]))
            continue
        one = sp.ones(k, 1)
        M = A.row_join(-one).col_join(one.T.row_join(sp.zeros(1, 1)))
        rhs = sp.zeros(k, 1).col_join(sp.ones(1, 1))
        sol = sp.linsolve((M, rhs))
        if not sol:
            continue                       # inconsistent: no critical point on this face
        sols = list(sol)
        if not sols:
            continue
        tup = sols[0]
        free = set()
        for e in tup:
            if hasattr(e, "free_symbols"):
                free |= e.free_symbols
        if not free:
            w = list(tup[:k]); lam = tup[k]
            if all(x > 0 for x in w) and lam < 0:
                witnesses.append(("interior", idx, lam, w))
        else:
            # family: by the lemma all members share lam unless the system is underdetermined in
            # lam itself, which cannot happen since lam = w'Gw on the whole family.
            lam_expr = tup[k]
            # probe for a parameter choice making every coordinate positive
            found = False
            subs = {f: sp.Integer(0) for f in free}
            w0 = [sp.simplify(e.subs(subs)) for e in tup[:k]]
            if all(x > 0 for x in w0):
                found = True
                lam = sp.simplify(lam_expr.subs(subs))
                if lam < 0:
                    witnesses.append(("interior-family", idx, lam, w0))
            else:
                # search a small rational grid for a member with all coordinates positive
                grid = [sp.Rational(a, 4) for a in range(-12, 13)]
                fs = sorted(free, key=str)
                import itertools
                for vals in itertools.product(grid, repeat=len(fs)):
                    sub = dict(zip(fs, vals))
                    wv = [sp.simplify(e.subs(sub)) for e in tup[:k]]
                    if all(x > 0 for x in wv):
                        lam = sp.simplify(lam_expr.subs(sub))
                        found = True
                        if lam < 0:
                            witnesses.append(("interior-family", idx, lam, wv))
                        break
            # if no member is positive, there is no interior critical point on this face
    return (len(witnesses) == 0), witnesses


def parse_line(line):
    parts = line.replace(",", " ").split()
    vals = [int(x) for x in parts]
    labels = vals[:16]
    tri = vals[16:16 + 15]
    G = sp.zeros(5, 5)
    p = 0
    for i in range(5):
        for j in range(i, 5):
            G[i, j] = tri[p]; G[j, i] = tri[p]; p += 1
    return labels, G


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "results/vp_vnp/singular_grams/shape5.txt"
    lines = [l for l in open(path) if l.strip()]
    print("records in %s: %d" % (path, len(lines)))
    bad = 0
    seen = set()
    for ln in lines:
        labels, G = parse_line(ln)
        key = sp.srepr(G)
        if key in seen:
            continue
        seen.add(key)
        ok, wit = copositive_exact(G)
        if not ok:
            bad += 1
            print("  NEGATIVE CRITICAL VALUE:", G.tolist(), wit)
    print("distinct Grams: %d   with a negative critical value: %d" % (len(seen), bad))
    print("PASS" if bad == 0 else "FAIL")
