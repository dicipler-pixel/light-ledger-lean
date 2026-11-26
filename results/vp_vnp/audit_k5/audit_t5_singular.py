#!/usr/bin/env python3
"""Exact audit of the singular full-face records produced by audit_t5.cpp."""
from collections import Counter
import sympy as sp

seen = {}
for line in open("audit_t5_singular.txt"):
    z = tuple(map(int, line.split()))
    assert len(z) == 14
    seen.setdefault(z[4:], z[:4])

stats = Counter()
worst = []
for tri, splits in sorted(seen.items()):
    a,ab,ac,ad,b,bc,bd,c,cd,d = tri
    G = sp.Matrix([[a,ab,ac,ad],[ab,b,bc,bd],[ac,bc,c,cd],[ad,bd,cd,d]])
    one = sp.ones(4,1)
    M = G.row_join(-one).col_join(one.T.row_join(sp.zeros(1,1)))
    rhs = sp.zeros(4,1).col_join(sp.ones(1,1))
    sol = sp.linsolve((M,rhs))
    if not sol:
        stats["inconsistent"] += 1
        continue
    tup = list(sol)[0]
    free = set().union(*(e.free_symbols for e in tup))
    lam = sp.simplify(tup[4])
    if not free:
        stats["unique"] += 1
        assert all(sp.simplify(e) == e for e in tup)
        assert M*sp.Matrix(tup) == rhs
        if all(w > 0 for w in tup[:4]):
            stats["unique_positive"] += 1
            if lam < 0:
                stats["negative"] += 1
                worst.append((splits,tri,tup))
    else:
        stats["family"] += 1
        # The bordered lemma proves that lambda is the same on the whole family.
        assert all(v not in lam.free_symbols for v in free), (splits, tri, tup)
        assert M*sp.Matrix(tup) == rhs
        if lam < 0:
            # Conservatively flag it even if no positive member exists.
            stats["negative_family_lambda"] += 1
            worst.append((splits,tri,tup))
        else:
            stats["family_lambda_nonnegative"] += 1
        stats["family_lambda_zero" if lam == 0 else "family_lambda_positive"] += 1

print("placement records:", sum(1 for _ in open("audit_t5_singular.txt")))
print("distinct singular Grams:", len(seen))
for k in sorted(stats):
    print(f"{k}: {stats[k]}")
if worst:
    print("NEGATIVE WITNESSES:")
    for x in worst[:20]: print(x)
print("VERDICT:", "PASS" if not worst else "FAIL")
raise SystemExit(bool(worst))
