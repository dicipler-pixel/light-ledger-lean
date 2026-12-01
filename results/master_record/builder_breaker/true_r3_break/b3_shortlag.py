# SCRIPT: B3_SHORTLAG
# Attack on Lemma S1 (tangent ladder + distinct gaps) and its 3/4 ceiling, and on the c >= 0.8 bin.
#  (1) Zmin exactness: brute force over ALL sets of k-1 distinct positive integers with sum L (small k, L, every u) of
#      min sum (G - u)_+, against the builder's closed-form Zmin. A mismatch breaks the lemma's arithmetic.
#  (2) Is 3/4 the ceiling of the RUNG, or of the lemma? Build distinct-gap sets (NOT Sidon) with k ~ u ~ sqrt N whose
#      windows of length u hold at most 2 marks: if their LAG(u)/N reaches about 3/4, the rung is tight (count-only gap
#      information can never prove more), and any proof must use non-consecutive spans. Also: can such a set be made Sidon
#      (greedy repair)? If a Sidon set with c >= 0 gets LAG(sqrt N) near 3/4 N, the lemma's hypothesis c >= c0 is essential.
#  (3) The c >= 0.8 bin: how many rulers, how many are optimal, at which u = ceil(sqrt N), and whether LAG = 0 there is
#      simply "every lag below u is used", u = 5..9 (enumerated rulers 6..11 marks from the round-1 break).
import sys, json, math, itertools
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r3"); sys.path.insert(0, "/home/claude/bb/true_r1"); sys.path.insert(0, "/home/claude/bb/true_r1_break")
from r3_shortlag import Zmin
from brk_lib import ledger_float, sidon, lag_mult


def brute_Zmin(k, L, u):
    best = None
    def rec(parts, last, rem, left):
        nonlocal best
        if left == 0:
            if rem == 0:
                z = sum(max(0, g - u) for g in parts)
                best = z if best is None or z < best else best
            return
        # remaining 'left' distinct values all > last: minimal sum
        for g in range(last + 1, rem + 1):
            mn = g * left + left * (left - 1) // 2
            if mn > rem:
                break
            rec(parts + [g], g, rem - g, left - 1)
    rec([], 0, L, k - 1)
    return best

bad = 0; n = 0
for k in range(4, 9):
    for L in range(k * (k - 1) // 2, k * (k - 1) // 2 + 30):
        for u in range(2, 12):
            b = brute_Zmin(k, L, u); z = Zmin(k, L, u); n += 1
            if b != z:
                bad += 1
                if bad <= 5:
                    print("  Zmin mismatch k=%d L=%d u=%d brute=%s closed=%s" % (k, L, u, b, z))
print("(1) Zmin closed form vs brute force: %d cases, %d mismatches" % (n, bad))

# (2) distinct-gap construction reaching the ceiling
print("(2) distinct-gap (fake) sets with windows holding <= 2 marks:")
for u in (20, 40, 80, 160):
    k = u; m = u // 2
    big = [u + 1 + i for i in range(m)]            # m distinct gaps above u
    small = [u - i for i in range(k - 1 - m)]      # the rest, top distinct values <= u
    # interleave big and small so that two consecutive smalls never sit together (a window of length u then holds <= 2)
    gaps = []
    for i in range(k - 1):
        gaps.append(big[i // 2] if i % 2 == 0 and i // 2 < len(big) else small.pop(0) if small else big[i // 2])
    gaps = gaps[:k - 1]
    assert len(set(gaps)) == len(gaps)
    A = np.concatenate([[0], np.cumsum(gaps)]).astype(int).tolist(); N = A[-1] + 1
    uu = math.isqrt(N - 1) + 1
    Lr = ledger_float(A, uu)
    r = lag_mult(A, uu); maxmult = int(r[1:uu].max())
    print("   u-design %3d: k=%3d N=%6d ceil(sqrtN)=%3d  LAG/N = %.3f  (S1 bound/N for these k,N: %.3f)  Sidon: %s  max lag multiplicity below u: %d"
          % (u, k, N, uu, Lr["LAG"] / N, (2 * (N + uu - 1) / uu ** 2) * (uu * (uu - 1) / 2 - (k * uu - (N + uu - 1)) - Zmin(k, N - 1, uu)) / N, sidon(A), maxmult))

# (3) c >= 0.8 bin
print("(3) the c >= 0.8 bin in the enumerated populations (all rulers of k marks up to G(k)+extra):")
for k in (6, 7, 8, 9, 10, 11):
    R = json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k))
    G = min(r[-1] for r in R)
    hi = [A for A in R if (k - math.sqrt(A[-1] + 1)) / (A[-1] + 1) ** 0.25 >= 0.8]
    lens = sorted(set(A[-1] for A in hi))
    maxlag = max((ledger_float(A, math.isqrt(A[-1]) + 1)["LAG"] / (A[-1] + 1)) for A in hi) if hi else float("nan")
    # how many lags below u are used by EVERY ruler of length G..G+3 regardless of c
    near = [A for A in R if A[-1] <= G + 3]
    zero_near = np.mean([ledger_float(A, math.isqrt(A[-1]) + 1)["LAG"] == 0 for A in near])
    print("   k=%2d: c>=0.8 rulers %3d (lengths %s, optimum %d), max LAG(ceil sqrtN)/N %.3f, u = %s | share with LAG=0 among ALL rulers of length <= G+3: %.2f (n=%d)"
          % (k, len(hi), lens, G, maxlag, sorted(set(math.isqrt(A[-1]) + 1 for A in hi)), zero_near, len(near)))
