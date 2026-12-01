# SCRIPT: BRK2_ARROW_SPLIT
# Exact split of the depth-1 feedback readouts into a PAIR part and a TRIPLE part.
#   w1_t(x) = beta * sum_{t' = e-1 .. t-1} n_{t'}(x),  e = x-u+1 (first window holding x), n_{t'}(x) = #{y in I_{t'}: 0<|y-x|<s}
#   (the entering mark already receives beta*H w0 of the window it enters from; this matches r2_lib.feedback, checked below).
#   sumR = sum_t sum_{x in I_t} w1_t(x) * #{z > t+u-1 : z - x < s}
#   sumL = sum_t sum_{x in I_t} w1_t(x) * #{z < t     : x - z < s}
# In sumL the mark z beyond the left wall can be the SAME mark y that sat in a past window (y = z): those terms involve only
# the pair (x, z), so they are a function of the difference multiset (blind). In sumR, y = z is impossible (a mark beyond the
# right wall was never in a past window). O_1 with the pair part removed is the genuinely three-point orientation.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2")
from r2_lib import feedback, random_matched

def split(A, u, s):
    A = sorted(A); Aa = np.array(A); N = A[-1] + 1
    R = L = Ldiag = 0
    # cumulative n_{t'}(x) per mark, built window by window
    for x in A:
        e = x - u + 1
        acc = 0                       # sum_{t' = e-1}^{t-1} n_{t'}(x)
        # per-y residence count, for the diagonal: c_y = #{t' in [e-1, t-1]: y in I_{t'}}
        near = [y for y in A if 0 < abs(y - x) < s]
        cy = {y: 0 for y in near}
        for t in range(e, x + 1):     # windows holding x
            tp = t - 1                # add window t-1 to the residence sum
            for y in near:
                if tp <= y <= tp + u - 1:
                    cy[y] += 1; acc += 1
            nr = int(np.sum((Aa > t + u - 1) & (Aa - x < s)))
            zl = [z for z in A if z < t and x - z < s]
            R += acc * nr; L += acc * len(zl)
            Ldiag += sum(cy.get(z, 0) for z in zl)
    return R, L, Ldiag

rng = np.random.default_rng(8)
# check against r2_lib
mx = 0
for A in ([0, 2, 7, 18, 22, 31], [0, 1, 4, 9, 15, 22, 32, 34]):
    for u in (5, 9, 14):
        R, L, _ = split(A, u, u); R2, L2, _x = feedback(A, u, u, 1, beta=1.0)
        mx = max(mx, abs(R - R2[1]), abs(L - L2[1]))
print("check against r2_lib depth-1 sums: max abs difference %g" % mx)

def orient(R, L):
    return (R - L) / (R + L)

rows = {}
sets = {}
for kk in (8, 9, 10):
    Rr = json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % kk))
    sets["rulers%d" % kk] = [Rr[i] for i in rng.choice(len(Rr), min(150, len(Rr)), replace=False)]
sets["random_matched9"] = [random_matched(A, rng) for A in sets["rulers9"]]
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import load_records, singer, best_cut, dilate
rec = [A for k, L, A in load_records() if 29 <= k <= 140][::6]
sets["records29_140"] = rec
sets["random_matched_rec"] = [random_matched(A, rng) for A in rec]
S, v = singer(31)
sets["singer31"] = [best_cut(dilate(S, v, int(l)), v) for l in rng.choice([l for l in range(1, v) if math.gcd(l, v) == 1], 12, replace=False)]
for name, L_ in sets.items():
    o_full = []; o_tri = []; diag_share = []
    for A in L_:
        N = A[-1] + 1; k = len(A); u = int(round(math.sqrt(k * N)))
        R, L, Ld = split(A, u, u)
        o_full.append(orient(R, L)); o_tri.append(orient(R, L - Ld)); diag_share.append(Ld / L)
    o_full = np.array(o_full); o_tri = np.array(o_tri)
    rows[name] = dict(n=len(L_), O1_median=float(np.median(o_full)), O1_sd=float(o_full.std()),
                      O1_triple_median=float(np.median(o_tri)), O1_triple_sd=float(o_tri.std()),
                      pair_share_of_pull=float(np.median(diag_share)))
    print("%-20s n=%3d  O_1 median %+.4f (sd %.3f)   triple-only O_1 median %+.4f (sd %.3f)   pair share of pull %.3f" %
          (name, len(L_), rows[name]["O1_median"], rows[name]["O1_sd"], rows[name]["O1_triple_median"], rows[name]["O1_triple_sd"], rows[name]["pair_share_of_pull"]))
json.dump(rows, open("/home/claude/bb/true_r2_break/brk2_arrow_split_out.json", "w"), indent=1)
