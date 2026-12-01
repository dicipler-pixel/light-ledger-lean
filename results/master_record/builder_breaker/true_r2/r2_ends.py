# SCRIPT: R2_ENDS
# Push and pull at the two ends.
# (1) Shortest-window end law (derived): if W = s_i .. s_{i+k'-1} is a shortest window holding k' consecutive marks of a cyclic
#     set, then for every j: (s_{i+k'-1+j} - s_{i+k'-1}) >= (s_{i+j} - s_i)  [the j gaps pushed in from outside the right wall
#     outweigh the first j gaps inside the left wall]  and the mirror statement at the other end. Checked on every j for
#     Singer dilates (it must hold; a failure means the shortest-window code is wrong).
#     Consequence measured: the inside end gaps over the mean gap, for shortest windows against random windows.
# (2) Record event law (derived): if ruler k is k consecutive marks of ruler k+1 (one mark added at one end, gap g_new), then
#     E_{k+1} - E_k = 2k + 1 - g_new exactly (E = k^2 - N). So the excess k^2 - N grows exactly when the new end gap is
#     shorter than 2k+1 (about twice the mean gap). Checked exactly on every nested consecutive pair in the record file,
#     then read before and after each excess-record event (first k at which k - floor(sqrt N) reaches a new value).
import sys, math, json
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2")
from r2_lib import *

rng = np.random.default_rng(3)
out = {}
# (1)
viol = 0; checks = 0; ratios = {"shortest": [], "random": []}
for p in (31, 61, 101):
    S, v = singer2(p)
    units = [l for l in range(2, v) if math.gcd(l, v) == 1]
    for lam in rng.choice(units, 40, replace=False).tolist():
        Dl = sorted(lam * x % v for x in S); n = len(Dl)
        D2 = np.array(Dl + [x + v for x in Dl] + [x + 2 * v for x in Dl])
        for frac in (0.5, 0.8, 0.95):
            kp = int(round(frac * n))
            W, i0 = shortest_window(Dl, v, kp)
            i = i0 + n  # work in the middle copy so shifts both ways stay in range
            for j in range(1, n - kp + 1):
                checks += 2
                viol += (D2[i + kp - 1 + j] - D2[i + kp - 1]) < (D2[i + j] - D2[i])
                viol += (D2[i] - D2[i - j]) < (D2[i + kp - 1] - D2[i + kp - 1 - j])
            g = np.diff(W); ratios["shortest"].append((g[0] + g[-1]) / (2 * g.mean()))
            Wr = random_window(Dl, v, kp, rng); gr = np.diff(Wr); ratios["random"].append((gr[0] + gr[-1]) / (2 * gr.mean()))
print("(1) shortest-window end law: %d inequalities checked, %d violations" % (checks, viol))
for kk, x in ratios.items():
    x = np.array(x); print("    end gaps / mean gap, %-8s windows: median %.2f mean %.2f (n=%d)" % (kk, np.median(x), x.mean(), len(x)))
out["end_law"] = dict(checks=checks, violations=int(viol), shortest_median=float(np.median(ratios["shortest"])), random_median=float(np.median(ratios["random"])))

# (2)
rec = load_records()
ks = sorted(rec)
def nest(A, B):
    k = len(A)
    for C, tag in ((A, "same"), (mirror(A), "mirror")):
        for i in range(len(B) - k + 1):
            if [x - B[i] for x in B[i:i + k]] == C:
                return i, tag
    return None
rows = []; law_ok = 0; law_n = 0
best = -1
for k in ks:
    if k < 6:
        continue
    N = rec[k][-1] + 1; e = k - math.isqrt(N)
    event = e > best; best = max(best, e)
    row = dict(k=k, N=N, excess_floor=e, event=bool(event))
    if k + 1 in rec:
        B = rec[k + 1]; r = nest(rec[k], B)
        if r is not None:
            i, tag = r; g_new = B[-1] - B[-2] if i == 0 else B[1] - B[0]
            Nb = B[-1] + 1; lhs = ((k + 1) ** 2 - Nb) - (k * k - N); rhs = 2 * k + 1 - g_new
            law_n += 1; law_ok += lhs == rhs
            row.update(nested_next=True, added_at=("right" if i == 0 else "left"), g_new=g_new, g_over_2k1=g_new / (2 * k + 1), dE=lhs)
        else:
            row.update(nested_next=False)
    rows.append(row)
print("(2) record event law E_{k+1}-E_k = 2k+1-g_new: holds on %d of %d nested consecutive pairs (pairs nested: %d of %d)"
      % (law_ok, law_n, law_n, sum(1 for k in ks if k >= 6 and k + 1 in rec)))
nested = [r for r in rows if r.get("nested_next")]
gr = np.array([r["g_over_2k1"] for r in nested])
print("    g_new/(2k+1) over all nested steps: median %.2f, share below 1 (excess grows) %.2f" % (np.median(gr), (gr < 1).mean()))
ev = [r for r in rows if r["event"] and r["k"] >= 29]
print("    excess-record events (k >= 29) and the step INTO each event (ruler k-1 -> k):")
byk = {r["k"]: r for r in rows}
for r in ev:
    prev = byk.get(r["k"] - 1)
    if prev and prev.get("nested_next"):
        print("      k=%5d excess %2d: step from k-1 nested, mark added at %-5s end, g_new/(2k-1) = %.2f, dE = %+d"
              % (r["k"], r["excess_floor"], prev["added_at"], prev["g_over_2k1"], prev["dE"]))
    else:
        print("      k=%5d excess %2d: ruler k-1 is not a sub-window of ruler k (a different window / construction)" % (r["k"], r["excess_floor"]))
out["events"] = rows
json.dump(out, open("/home/claude/bb/true_r2/r2_ends_out.json", "w"), indent=0, default=float)
