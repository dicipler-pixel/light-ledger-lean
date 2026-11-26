#!/usr/bin/env python3
"""The two-cut constant, exhaustively and exactly:  max |Psi(A,B)|/sqrt(Phi(A)Phi(B)) over all
disjoint nonempty A, B with A u B != S.

Why it is needed.  The k <= 3 star case is closed on the boundary of the weight simplex by the
two-cut bound, so the constant in the note (11/(8 sqrt 2) = 0.9722718) is load-bearing, not
decoration.  two_cut.py exhibits the witness and says the maximum over all disjoint pairs "is
asserted by two independent exhaustive runs ... I have not reproduced that exhaustively myself".
This script does reproduce it, over all 3^16 = 43,046,721 assignments of each matrix to A, to B,
or to the rest.

Method.  For disjoint A, B put U = A u B.  The cut identity 2 Psi(A,B) = Phi(A) + Phi(B) - Phi(U)
turns the ratio into a function of three precomputed cut values, so the whole search is three
lookups per assignment:

    ratio^2 = (Phi(A) + Phi(B) - Phi(U))^2 / (4 Phi(A) Phi(B)).

Phi is computed once for all 2^16 subsets (integer, exact).  The search keeps the best ratio in
floating point and re-checks the top candidates with Fractions, so no float is load-bearing.

Run: python3 results/vp_vnp/two_cut_exhaustive.py     (a couple of minutes)
"""
import numpy as np
from fractions import Fraction
from itertools import combinations

N = 16

def bits(x):
    return (x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1

def rk(x):
    a, b, c, d = bits(x)
    if x == 0:
        return 0
    return 2 if (a * d + b * c) % 2 else 1

pairs1 = [(x, y) for x, y in combinations(range(N), 2) if rk(x ^ y) == 1]
pairs2 = [(x, y) for x, y in combinations(range(N), 2) if rk(x ^ y) == 2]

# Phi for every subset, exactly
masks = np.arange(1 << N, dtype=np.int64)
m = np.array([bin(int(u)).count('1') for u in masks], dtype=np.int64)
cross1 = np.zeros(1 << N, dtype=np.int64)
cross2 = np.zeros(1 << N, dtype=np.int64)
for x, y in pairs1:
    cross1 += ((masks >> x) ^ (masks >> y)) & 1
for x, y in pairs2:
    cross2 += ((masks >> x) ^ (masks >> y)) & 1
Phi = 10 * m * (N - m) - 19 * cross2
assert np.all(Phi == 10 * cross1 - 9 * cross2)
assert int(Phi[1:(1 << N) - 1].min()) == 24 and int(Phi.max()) == 336
print(f"Phi: min {int(Phi[1:(1 << N) - 1].min())}, max {int(Phi.max())}, "
      f"distinct {len(set(Phi[1:-1].tolist()))} on nontrivial splits")

# check the cut identity on random disjoint pairs before using it
import random
rng = random.Random(5)
C = np.zeros((N, N), dtype=np.int64)
for x in range(N):
    for y in range(N):
        if x != y:
            C[x, y] = 10 if rk(x ^ y) == 1 else (-9 if rk(x ^ y) == 2 else 0)
def psi(A, B):
    ia = [(A >> x) & 1 for x in range(N)]
    ib = [(B >> x) & 1 for x in range(N)]
    return int(np.dot(np.array(ia), C @ np.array(ib)))
ok = True
for _ in range(2000):
    A = rng.getrandbits(N)
    B = rng.getrandbits(N) & ~A
    ok &= (2 * psi(A, B) == int(Phi[A]) + int(Phi[B]) - int(Phi[A | B]))
print("cut identity 2Psi = Phi(A)+Phi(B)-Phi(A u B) on 2000 random disjoint pairs:", ok)
assert ok

FULL = (1 << N) - 1
best = (-1.0, None)
best_neg = (-1.0, None)
best_nested = (-1.0, None)
cands = []
CHUNK = 3 ** 9
total = 3 ** N
digits = np.empty((CHUNK, N), dtype=np.int64)
weights = (3 ** np.arange(N)).astype(np.int64)
done = 0
for start in range(0, total, CHUNK):
    stop = min(start + CHUNK, total)
    idx = np.arange(start, stop, dtype=np.int64)[:, None]
    # base-3 digits, most significant last
    q = idx.copy()
    Amask = np.zeros(stop - start, dtype=np.int64)
    Bmask = np.zeros(stop - start, dtype=np.int64)
    for x in range(N):
        d = q[:, 0] % 3
        q = q // 3
        Amask |= ((d == 1).astype(np.int64) << x)
        Bmask |= ((d == 2).astype(np.int64) << x)
    U = Amask | Bmask
    good = (Amask != 0) & (Bmask != 0) & (U != FULL)
    A, B, Uu = Amask[good], Bmask[good], U[good]
    pa, pb, pu = Phi[A], Phi[B], Phi[Uu]
    psiv = (pa + pb - pu) // 2                    # exact integer: 2 Psi = pa + pb - pu
    num = (pa + pb - pu).astype(np.float64) ** 2
    den = (4 * pa * pb).astype(np.float64)
    r2 = num / den
    k = int(np.argmax(r2))
    if r2[k] > best[0]:
        best = (float(r2[k]), (int(A[k]), int(B[k])))
    # the NEGATIVE side only: negative G values are the ones a proof cannot ignore
    negmask = psiv < 0
    if negmask.any():
        r2n = np.where(negmask, r2, -1.0)
        kn = int(np.argmax(r2n))
        if r2n[kn] > best_neg[0]:
            best_neg = (float(r2n[kn]), (int(A[kn]), int(B[kn])))
    # NESTED pairs: T = S u D, and G(S,T) = Phi(S) - G(S,D) exactly
    nested_val = pa - psiv
    num2 = nested_val.astype(np.float64) ** 2
    den2 = (pa * pu).astype(np.float64)
    r2m = np.where(nested_val < 0, num2 / den2, -1.0)
    km = int(np.argmax(r2m))
    if r2m[km] > best_nested[0]:
        best_nested = (float(r2m[km]), (int(A[km]), int(B[km])))
    # keep the top few for an exact re-check
    top = np.argsort(r2)[-4:]
    cands.extend((float(r2[t]), int(A[t]), int(B[t])) for t in top)
    done += stop - start
print(f"assignments searched: {done} of {total}")

cands.sort(reverse=True)
print("top candidates, re-checked exactly:")
seen = set()
for val, A, B in cands[:40]:
    if (A, B) in seen:
        continue
    seen.add((A, B))
    pa, pb, ps = int(Phi[A]), int(Phi[B]), psi(A, B)
    r2 = Fraction(ps * ps, pa * pb)
    print(f"  A = {A:#06x} ({bin(A).count('1')} pts), B = {B:#06x} ({bin(B).count('1')} pts): "
          f"Psi = {ps}, Phi = {pa}, {pb}, ratio^2 = {r2} = {float(r2):.9f}, "
          f"ratio = {float(r2) ** 0.5:.10f}")
    if len(seen) >= 3:
        break
print("\nthe three regimes:")
for tag, (val, AB) in (("all pairs, |Psi|", best), ("NEGATIVE side only, -Psi", best_neg),
                       ("NESTED pairs, -G(S,T)", best_nested)):
    A_, B_ = AB
    pa, pb, pu = int(Phi[A_]), int(Phi[B_]), int(Phi[A_ | B_])
    if tag.startswith("NESTED"):
        ps, den = pa - psi(A_, B_), pa * pu
    else:
        ps, den = psi(A_, B_), pa * pb
    print(f"  {tag}: ratio^2 = {val:.12f}, exact = {Fraction(ps * ps, den)} "
          f"(signed value {ps}) at A = {A_:#06x}, B = {B_:#06x}, Phi = {pa}, {pb}, {pu}")
print(f"claimed: ratio^2 = 121/128 = {float(Fraction(121,128)):.9f}, "
      f"ratio = 11/(8 sqrt2) = {float(Fraction(121,128))**0.5:.10f}")
A, B = best[1]
print(f"best found: ratio^2 = {float(best[0]):.12f} at A = {A:#06x}, B = {B:#06x}, "
      f"exact = {Fraction(psi(A,B)**2, int(Phi[A]) * int(Phi[B]))}")
