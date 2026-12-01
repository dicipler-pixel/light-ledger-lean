# SCRIPT: R2_ENDLEMMA_TEETH
# Does the Sidon end lemma use the Sidon property? Build NON-Sidon sets whose ends are packed (abar marks in the first
# and last abar positions, the rest spread) and check they fall BELOW the bound; then report the bound's size against u
# (the bound is order sqrt(N), Conjecture 2 needs order u).
import sys, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2")
from r2_lib import *
rng = np.random.default_rng(1)
below = 0; tot = 0
for N in (3000, 20000, 60000):
    k = int(math.sqrt(N)); u = int(N ** 0.75); T = N + u - 1; ab = int(math.ceil(k * u / T))
    mid = np.linspace(u, N - u, k - 2 * ab).astype(int).tolist()  # hole of length u after each packed end
    A = sorted(set(list(range(ab)) + mid + list(range(N - ab, N))))
    L = two_wall(A, u); b = sidon_end_bound(len(A), N, u); tot += 1
    below += float(L["EDGE_L"]) < b
    print("non-Sidon packed ends N=%d k=%d u=%d: EDGE_L=%.2f  bound=%.2f" % (N, len(A), u, float(L["EDGE_L"]), b))
print("packed non-Sidon sets below the Sidon end bound: %d of %d" % (below, tot))
rec = load_records()
for k in (28, 89, 293, 833, 2046, 3792):
    A = rec[k] if k != 28 else rec[28]; N = A[-1] + 1
    for x in (1,):
        u = int(round(x * N ** 0.75)); b = sidon_end_bound(k, N, u)
        L = ledger_float(A, u)
        print("rec%-5d u=N^3/4=%7d  Sidon end bound per wall %.1f  (x2 = %.4f u, %.2f sqrtN)   measured EDGE %.1f (%.3f u)"
              % (k, u, b, 2 * b / u, 2 * b / math.sqrt(N), L["EDGE"], L["EDGE"] / u))
