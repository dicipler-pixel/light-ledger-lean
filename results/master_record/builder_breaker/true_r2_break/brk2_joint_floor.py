# SCRIPT: BRK2_JOINT_FLOOR
# Joint two-end lemma (derived here): for j with 3(j+1) < L, C(j) + C'(j) <= H(j+1), where H(n) = the joint maximum
# (exact for n <= 26 from brk2_joint_end, above that the counting bound: largest b1+b2 with b1(b1-1)/2 + b2(b2-1)/2 <= n-1).
# Then (C-abar)^2 + (C'-abar)^2 >= 2 (abar - H/2)_+^2  when H/2 <= h, else the single-end terms.
# Compare EDGE_L + EDGE_R floor: old = 2 (T/u^2) sum (abar - h(j+1))_+^2  vs joint.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import load_records, exact_optima, A003022
G = dict(A003022); G[1] = 0
J = {r["n"]: r["h2"] for r in json.load(open("/home/claude/bb/true_r2_break/brk2_joint_end_out.json"))}
def h(n):
    return max(k for k, L in G.items() if L <= n - 1) if n <= 586 else math.sqrt(n) + n ** 0.25 + 1
def H(n):
    if n in J:
        return J[n]
    b = int(math.isqrt(2 * (n - 1))) + 2
    best = 0
    for b1 in range(0, b + 1):
        rem = n - 1 - b1 * (b1 - 1) // 2
        if rem < 0:
            break
        b2 = int((1 + math.sqrt(1 + 8 * rem)) / 2)
        best = max(best, b1 + b2)
    return best
def floors(k, N, u):
    T = N + u - 1; ab = k * u / T; o = jn = 0.0
    for j in range(u - 1):
        n = j + 1
        if ab <= 0:
            break
        hs = h(n); o += 2 * max(ab - hs, 0) ** 2
        if 3 * n < N - 1:
            Hn = H(n); c = min(Hn / 2, hs); jn += 2 * max(ab - c, 0) ** 2 if Hn / 2 <= hs else 2 * max(ab - hs, 0) ** 2
        else:
            jn += 2 * max(ab - hs, 0) ** 2
        if hs > ab + 5 and n > 30:
            break
    return T / u ** 2 * o, T / u ** 2 * jn
rows = []
sets = [(k, A) for k, A in exact_optima().items()] + [(k, A) for k, L, A in load_records() if k in (29, 54, 89, 138, 293, 606, 1312, 2046, 3792)]
for k, A in sets:
    N = A[-1] + 1
    for lab, u in (("N^3/4", int(round(N ** 0.75))), ("2N^3/4", int(round(2 * N ** 0.75)))):
        o, jn = floors(k, N, u)
        rows.append(dict(k=k, N=N, u=u, lab=lab, old=o, joint=jn, ratio=jn / o if o else None, old_over_u=o / u, joint_over_u=jn / u))
        if k in (10, 20, 28, 29, 138, 606, 2046, 3792):
            print("k=%5d %-7s u=%6d  old floor/u %.4f  joint floor/u %.4f  ratio %s" % (k, lab, u, o / u, jn / u, ("%.2f" % (jn / o)) if o else "-"))
r = [x["ratio"] for x in rows if x["ratio"]]
print("ratio joint/old over %d readings: min %.2f median %.2f max %.2f; largest joint floor/u %.4f" % (len(r), min(r), float(np.median(r)), max(r), max(x["joint_over_u"] for x in rows)))
json.dump(rows, open("/home/claude/bb/true_r2_break/brk2_joint_floor_out.json", "w"), indent=1)
