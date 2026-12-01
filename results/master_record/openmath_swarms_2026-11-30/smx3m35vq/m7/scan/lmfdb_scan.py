#!/usr/bin/env python3
"""LMFDB-scope keyword scan over the whole repository text tree.

Run from the project root:
    python3 .ultramath/smx3m35vq/m7/scan/lmfdb_scan.py

Records, per keyword, how many files and how many lines match, so a negative
result ("the Atlas makes no number-field / elliptic-curve / L-function claim
this database can settle") is auditable.
"""
import os, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SKIP_DIRS = {'.git', '.ultramath', '.scratch', '.skill', 'node_modules', '__pycache__'}
SKIP_EXT = {'.pdf', '.png', '.jpg', '.jpeg', '.gif', '.zip', '.gz', '.pyc', '.so',
            '.woff', '.ttf', '.ico', '.svg'}

KEYWORDS = [
    # number fields / algebraic number theory
    "number field", "quadratic field", "cubic field", "quartic field",
    "cyclotomic", "zeta_3", "root of unity",
    "class number", "class group", "ideal class", "ring of integers",
    "ramif", "splits completely", "split completely", "splitting field",
    "galois", "hilbert class", "fundamental unit",
    "discriminant", "p-adic",
    # elliptic curves / abelian varieties
    "elliptic curve", "j-invariant", "congruent number", "mordell", "birch",
    "abelian variety", "genus 2", "genus-2", "hyperelliptic",
    # L-functions / modular forms
    "l-function", "euler product", "modular form", "newform", "hecke",
    "maass", "bianchi", "hilbert modular", "automorphic",
    "artin representation", "riemann zeta", "riemann hypothesis",
    # characters / character sums
    "dirichlet character", "dirichlet l", "character mod", "quadratic character",
    "legendre symbol", "jacobi symbol", "kronecker symbol", "gauss sum",
    "ramanujan sum", "character sum",
    # the two specific items named in the assignment
    "singer", "difference set", "ord_p", "1 mod 3", "c_d(", "gcd(d,t)",
    # topology (for the pi-base half of the audit)
    "hausdorff", "compact", "metrizab", "paracompact", "separation axiom",
    "t1 space", "t_1", "normal space", "regular space", "connected",
    "contractible", "fundamental group", "covering space", "simply connected",
    "dimension", "cat(0)", "nonpositively curved", "non-positively curved",
    "hyperbolic", "gromov", "hadamard", "geodesic", "manifold", "topolog",
]

def iter_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for fn in sorted(filenames):
            if os.path.splitext(fn)[1].lower() in SKIP_EXT:
                continue
            yield os.path.relpath(os.path.join(dirpath, fn), ROOT)

def main():
    files = list(iter_files())
    print("# files scanned: %d  (root %s)" % (len(files), ROOT))
    print("# skipped dirs: %s" % sorted(SKIP_DIRS))
    counts = {k: [0, 0, collections.Counter()] for k in KEYWORDS}
    for rel in files:
        try:
            with open(os.path.join(ROOT, rel), 'r', encoding='utf-8', errors='replace') as f:
                low = f.read().lower()
        except (IsADirectoryError, PermissionError, OSError):
            continue
        for k in KEYWORDS:
            kl = k.lower()
            if kl in low:
                counts[k][0] += 1
                counts[k][1] += low.count(kl)
                counts[k][2][rel] = low.count(kl)
    print()
    print("%-26s %6s %7s   top files" % ("keyword", "files", "hits"))
    for k in KEYWORDS:
        f, h, top = counts[k]
        tops = ', '.join("%s:%d" % (a, b) for a, b in top.most_common(3))
        print("%-26s %6d %7d   %s" % (k, f, h, tops))

if __name__ == '__main__':
    main()
