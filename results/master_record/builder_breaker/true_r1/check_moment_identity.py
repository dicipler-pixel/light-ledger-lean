# SCRIPT: CHECK_MOMENT_IDENTITY
# Theorem D check: sum_t C(a_t, r) = sum_{i<j, a_j-a_i<u} (u-(a_j-a_i)) * C(j-i-1, r-2), r = 2,3,4,5,
# on exact optimal rulers, a Singer cut and the homometric pair; and the r=3 reading on the pair at every u.
import sys
from math import comb
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import *
from eye_ledger import window_counts

def lhs(A, u, r):
    N = A[-1] + 1
    _, a = window_counts(A, N, u)
    return sum(comb(int(x), r) for x in a)

def rhs(A, u, r):
    k = len(A)
    return sum((u - (A[j] - A[i])) * comb(j - i - 1, r - 2) for i in range(k) for j in range(i + 1, k) if A[j] - A[i] < u)

tests = [exact_optima()[k] for k in (12, 20, 28)] + [best_cut(*singer(31))] + [HOMO_R, HOMO_S]
ok = 0; tot = 0
for A in tests:
    N = A[-1] + 1
    for u in sorted(set([3, 7, int(N ** 0.5), int(N ** 0.75), N // 2, N - 1])):
        for r in (2, 3, 4, 5):
            tot += 1; ok += lhs(A, u, r) == rhs(A, u, r)
print("identity holds in %d of %d cases" % (ok, tot))
print("homometric third window moment sum_t C(a_t,3), u=2..31:")
print(" R:", [lhs(HOMO_R, u, 3) for u in range(2, 32)])
print(" S:", [lhs(HOMO_S, u, 3) for u in range(2, 32)])
