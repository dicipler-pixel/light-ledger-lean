# SCRIPT: BRK_LEDGER_EXACT
# Attack 1: re-check Theorem A  k^2 - N = BOUND - EDGE - LAG - INTERIOR  in exact rationals, own code, fresh sets,
# including window lengths the builder never used (u = 1, 2, N-1, N, N+5, 2N) and non-Sidon sets (the identity is algebra;
# for non-Sidon sets Delta can go negative and the bound statement fails, but the identity must still hold).
# Fails if: any off-by-one in T, in the edge/interior split, in BOUND, or in the lag weights.
import sys, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import *

rng = np.random.default_rng(2026)
sets = []
rec = load_records()
for k in sorted(rec):
    if 2 <= k <= 3999 and (k <= 40 or k % 97 == 0 or k in (606, 833, 1312, 2046, 3792)):
        sets.append(("record", rec[k]))
for p in (5, 7, 11, 13, 31, 37, 43):
    S, v = singer2(p)
    g = gaps(S, v)
    for gi in rng.choice(len(S), 3, replace=False):  # random cuts, not the largest gap
        sets.append(("singer2_cut_p%d" % p, cut_at(S, v, int(gi))))
    lam = int(rng.integers(2, v))
    while math.gcd(lam, v) != 1:
        lam += 1
    D = sorted(lam * x % v for x in S)
    sets.append(("singer2_dil_p%d" % p, cut_at(D, v, int(np.argmax(gaps(D, v))))))
for p in (7, 11, 23, 41):
    B, m = bose2(p); sets.append(("bose2_p%d" % p, cut_at(B, m, int(rng.integers(0, p)))))
    R, m = ruzsa(p); sets.append(("ruzsa_p%d" % p, cut_at(R, m, int(np.argmax(gaps(R, m))))))
for (k, N) in ((5, 20), (12, 100), (30, 400)):
    A = sorted(rng.choice(N, k, replace=False)); A = [int(x - A[0]) for x in A]
    sets.append(("random_nonSidon", A))
sets.append(("homometric_R", [0, 2, 7, 18, 22, 31])); sets.append(("homometric_S", [0, 2, 15, 20, 24, 31]))

n = 0; bad = 0; nonsidon_neg = 0
for name, A in sets:
    is_s = sidon(A)
    if not name.startswith("random"):
        assert is_s, name
    N = A[-1] + 1
    us = sorted(set([1, 2, 3, max(1, int(math.isqrt(N))), max(1, int(N ** 0.75)), max(1, N - 1), N, N + 5, 2 * N]))
    if N > 200000:
        us = [u for u in us if u <= 5000]  # exact Fractions on huge windows is slow; still covers u=1..3, sqrtN
    for u in us:
        L = ledger_exact(A, u)
        lhs = L["E"]; rhs = L["BOUND"] - L["EDGE"] - L["LAG"] - L["INT"]
        n += 1
        if lhs != rhs:
            bad += 1; print("FAIL", name, len(A), N, u, lhs, rhs)
        if not is_s and L["LAG"] < 0:
            nonsidon_neg += 1
print("sets", len(sets), "readings", n, "identity failures", bad)
print("non-Sidon readings with negative LAG (identity still holds, bound fails):", nonsidon_neg)
