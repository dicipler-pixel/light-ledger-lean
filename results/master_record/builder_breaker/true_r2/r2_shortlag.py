# SCRIPT: R2_SHORTLAG
# Short-lag lemma, proof attempt at second order, with its numbers.
# Lemma wanted: near-extremal Sidon sets (k >= sqrt N) have LAG(sqrt N) = O(N^(1/2+eps)).
# Attempt (derived, every step an inequality that must hold on every Sidon set):
#   (a) from Theorem A step 3 with V >= 0:   2 Delta(U) <= kU + U(U-1) - k^2 U^2 / (N+U-1)            for every U
#   (b) (u-d)_+ <= (u/U)(U-d)_+ for u <= U, so   Delta(u) <= (u/U) Delta(U)
#   (c) so LAG(u) = 2 T_u Delta(u)/u^2 <= (2 T_u/(u U)) Delta(U); take the best U >= u.
# Checks: (a) and (b) on every data set (they must hold); then the bound (c) at u = sqrt(N) against the measured LAG.
# If the best bound (c) is of order N while the measured LAG is tiny, the attempt FAILED THIS WAY: second-order
# information cannot see short lags at the mean-spacing scale (the diagonal term kU is the whole budget there).
import sys, math, json
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2")
from r2_lib import *

D = datasets(record_stride=1)
rows = []; fa = fb = 0; na = nb = 0
for name, kind, A in D:
    k = len(A); N = A[-1] + 1; u = max(2, int(round(math.sqrt(N))))
    Us = sorted(set([u] + [int(round(u * x)) for x in (1.5, 2, 3, 5, 8, 13, 20, 40)] + [int(N ** 0.75), int(math.sqrt(k * N))]))
    Us = [U for U in Us if u <= U <= N - 1]
    r = lag_mult(A, max(Us) + 1)
    def Delta(x):
        d = np.arange(1, x); return float(np.sum((x - d) * (1 - r[1:x])))
    Du = Delta(u); T = N + u - 1
    best = float("inf")
    for U in Us:
        DU = Delta(U)
        bound_a = (k * U + U * (U - 1) - k * k * U * U / (N + U - 1)) / 2
        na += 1; fa += DU > bound_a + 1e-6
        nb += 1; fb += Du > (u / U) * DU + 1e-6
        best = min(best, 2 * T / (u * U) * bound_a)
    lag = 2 * T * Du / u ** 2
    rows.append(dict(name=name, kind=kind, k=k, N=N, lag_over_N=lag / N, best_bound_over_N=best / N))
print("(a) violated %d of %d;  (b) violated %d of %d" % (fa, na, fb, nb))
for kd in ("optimal", "record", "big", "singer", "bose"):
    rr = [x for x in rows if x["kind"] == kd]
    if rr:
        print("%-8s n=%3d  measured LAG(sqrtN)/N max %.4f | best second-order bound /N: min %.3f median %.3f"
              % (kd, len(rr), max(x["lag_over_N"] for x in rr), min(x["best_bound_over_N"] for x in rr), float(np.median([x["best_bound_over_N"] for x in rr]))))
json.dump(rows, open("/home/claude/bb/true_r2/r2_shortlag_out.json", "w"), indent=0)
