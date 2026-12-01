# SCRIPT: BRK2_PACKED
# Search for a packed-end counterexample to Conjecture 2 (repaired): a Sidon set with c >= 0.5 and
# (EDGE + LAG)/u small at some u in {N^(3/4)/2, N^(3/4), sqrt(kN), 2N^(3/4)}.
# Method: simulated annealing over Golomb rulers with k marks and N <= Nmax(k) (largest N with c >= 0.5), moves keep the
# Sidon property exactly; objective = min over the four window lengths of theta(u) = (EDGE + LAG)/u.
# Seeds: the optimal ruler, and hand-built packed seeds (optimal sub-ruler blocks at both ends, holes behind them).
# Kill line written before the run: if any Sidon set with c >= 0.5 reaches theta < 0.10, Conjecture 2 fails this way at
# that size; if the best found stays >= 0.19 (the builder's measured floor), the attack fails this way.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import exact_optima, A003022, is_sidon

def theta_parts(A, u):
    A = np.asarray(A); k = len(A); N = int(A[-1]) + 1; T = N + u - 1; ab = k * u / T
    j = np.arange(u - 1)
    C = np.searchsorted(A, j, "right"); Cp = k - np.searchsorted(A, A[-1] - j, "left")
    EDGE = T / u ** 2 * (np.sum((C - ab) ** 2) + np.sum((Cp - ab) ** 2))
    used = np.zeros(u, bool)
    for i in range(k - 1):
        d = A[i + 1:] - A[i]; d = d[d < u]; used[d] = True
    dd = np.arange(1, u)
    LAG = 2 * T / u ** 2 * float(np.sum((u - dd) * (~used[1:])))
    # interior windows (fully inside) about the global mean
    ind = np.zeros(N, int); ind[A] = 1; cs = np.concatenate([[0], np.cumsum(ind)])
    a = cs[u:N + 1] - cs[0:N - u + 1]
    INT = T / u ** 2 * float(np.sum((a - ab) ** 2))
    ET = (u - 1) ** 2 / u - N / u + k * T / u
    return EDGE, LAG, INT, ET

def us(k, N):
    return sorted({max(2, int(round(N ** 0.75 / 2))), int(round(N ** 0.75)), int(round(math.sqrt(k * N))), min(N - 2, int(round(2 * N ** 0.75)))})

def score(A):
    k = len(A); N = A[-1] + 1
    best = (9, None)
    for u in us(k, N):
        E, Lg, I, ET = theta_parts(A, u)
        th = (E + Lg) / u
        if th < best[0]:
            best = (th, u)
    return best

def cval(k, N):
    return (k - math.sqrt(N)) / N ** 0.25

def nmax(k):
    x = (-0.5 + math.sqrt(0.25 + 4 * k)) / 2
    return int(x ** 4)

def diffs_ok(A):
    return is_sidon(A)

def feasible_positions(rest, NM):
    """all y such that rest + {y} is Sidon and fits in NM consecutive integers (vectorised)"""
    R = np.array(sorted(rest)); m = len(R)
    used = np.zeros(2 * NM + 2, bool)
    for i in range(m - 1):
        used[R[i + 1:] - R[i]] = True
    lo = int(R[-1]) - (NM - 1); hi = int(R[0]) + (NM - 1)
    Y = np.arange(lo, hi + 1)
    Y = Y[~np.isin(Y, R)]
    D = np.abs(Y[:, None] - R[None, :])
    ok = ~used[D].any(1)
    # new differences among themselves must be distinct: y - a = b - y  (y a midpoint) or |y-a| = |y-b|
    sums = set((R[:, None] + R[None, :])[np.triu_indices(m, 1)].tolist())
    ok &= ~np.isin(2 * Y, list(sums))
    return Y[ok]

def refill(rest, r, NM, rng, end_bias):
    A = list(rest)
    for _ in range(r):
        Y = feasible_positions(A, NM)
        if len(Y) == 0:
            return None
        if end_bias and rng.random() < 0.5:
            lo, hi = min(A), max(A)
            dist = np.minimum(np.abs(Y - lo), np.abs(Y - hi)); w = 1.0 / (1.0 + dist); w /= w.sum()
            y = int(rng.choice(Y, p=w))
        else:
            y = int(Y[int(rng.integers(0, len(Y)))])
        A.append(y)
    A = sorted(A); m0 = A[0]
    return [z - m0 for z in A]

def anneal(A0, k, NM, iters, rng, T0=0.05):
    A = sorted(A0); cur = score(A)[0]; best = (cur, list(A)); acc = 0
    for it in range(iters):
        temp = T0 * (1 - it / iters) + 1e-4
        r = int(rng.integers(1, 4))
        drop = set(rng.choice(k, r, replace=False).tolist())
        rest = [z for i, z in enumerate(A) if i not in drop]
        B = refill(rest, r, NM, rng, end_bias=True)
        if B is None or B == A:
            continue
        sc = score(B)[0]
        if sc < cur or rng.random() < math.exp(-(sc - cur) / temp):
            A, cur = B, sc; acc += 1
            if cur < best[0]:
                best = (cur, list(A))
    return best

def packed_seed(k, NM, b, rng, tries=300):
    """optimal b-mark ruler at the left end, its mirror at the right end (length NM-1), then random feasible fill"""
    small = {2: [0, 1], 3: [0, 1, 3], 4: [0, 1, 4, 6], 5: [0, 1, 4, 9, 11]}
    blk = small[b]; L = NM - 1
    base = sorted(set(blk) | {L - x for x in blk})
    if not is_sidon(base):
        return None
    for _ in range(tries):
        A = refill(base, k - len(base), NM, rng, end_bias=False)
        if A is not None and A[-1] + 1 <= NM:
            return A
    return None

rng = np.random.default_rng(2026)
opt = exact_optima()
results = []
for k in (10, 12, 14, 16, 18, 20, 24):
    NM = nmax(k) + 1   # N <= nmax
    base = opt[k]; bs = score(base)
    rec = dict(k=k, Nmax=NM - 1, optimum_theta=bs[0], optimum_u=bs[1], optimum_c=cval(k, base[-1] + 1))
    bestall = (9, None)
    seeds = [base]
    for b in (3, 4, 5):
        for _ in range(3):
            s_ = packed_seed(k, NM - int(rng.integers(0, 6)), b, rng)
            if s_ is not None:
                seeds.append(s_)
    rec["packed_seeds_built"] = len(seeds) - 1
    seed_scores = [score(s)[0] for s in seeds[1:]]
    rec["packed_seed_theta_min"] = min(seed_scores) if seed_scores else None
    for s in seeds:
        b = anneal(s, k, NM, 1500 if k <= 16 else 900, rng)
        if b[0] < bestall[0]:
            bestall = b
    A = bestall[1]; N = A[-1] + 1; th, u = score(A)
    E, Lg, I, ET = theta_parts(A, u)
    rec.update(best_theta=th, best_u=u, best_N=N, best_c=cval(k, N), best_marks=A, sidon=bool(is_sidon(A)),
               best_EDGE_over_u=E / u, best_LAG_over_u=Lg / u, best_INT_over_u=I / u,
               end_gaps=[A[1] - A[0], A[2] - A[1], A[-1] - A[-2], A[-2] - A[-3]], mean_gap=(N - 1) / (k - 1))
    results.append(rec)
    print("k=%2d Nmax=%4d | optimum theta %.3f (c=%.2f) | packed seeds %d, min theta %s | best found theta %.3f at u=%d, N=%d, c=%.2f, Sidon=%s; EDGE/u %.3f LAG/u %.3f INT/u %.3f; end gaps %s (mean gap %.1f)" %
          (k, NM - 1, bs[0], rec["optimum_c"], rec["packed_seeds_built"], ("%.3f" % rec["packed_seed_theta_min"]) if rec["packed_seed_theta_min"] else "-",
           th, u, N, rec["best_c"], rec["sidon"], E / u, Lg / u, I / u, rec["end_gaps"], rec["mean_gap"]))
json.dump(results, open("/home/claude/bb/true_r2_break/brk2_packed_out.json", "w"), indent=1)
