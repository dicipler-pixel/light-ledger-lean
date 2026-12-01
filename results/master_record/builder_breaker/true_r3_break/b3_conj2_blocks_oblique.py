# SCRIPT: B3_CONJ2_BLOCKS_OBLIQUE
# Three attacks in one file (each small):
# (1) Conjecture 2' (EDGE + LAG >= theta0 u - sqrt N on [N^(3/4)/2, 2N^(3/4)], c >= c0). For every set with c >= 0.5:
#     C_min = max over the range of (0.12 u - EDGE - LAG)/sqrt N  (the smallest multiple of sqrt N the data need), and
#     whether the statement is NON-TRIVIAL there (0.12 u > sqrt N somewhere in the range). Breaks "tested with room" if the
#     non-trivial cases are few or absent, or if C_min > 1 anywhere.
# (2) Three-block end lemma: does a third (interior) block ever BIND? For every enumerated ruler (6..11 marks) and every j,
#     slack3 = j - [C(j)(C(j)-1)/2 + C'(j)(C'(j)-1)/2 + b(b-1)/2], b = the largest count in an interval of length j+1 disjoint
#     from both end blocks. Binding = slack3 = 0 with b >= 2 (the third block is needed for equality). Also on records.
# (3) Atlas B123, oblique windows, once: Q_t = P_t + g P_t (D - D^T)(1 - P_t) is an oblique (idempotent, not self-adjoint)
#     window projector; <1_A, Q_t 1_A> = a_t + g F_t. Derived: sum_t (a_t + g F_t) = k u for every g (push = pull), and the
#     Cauchy-Schwarz step gains exactly T3^2 / sum F^2 at the best g. Checked: idempotence, the gain formula, and the gain's
#     size against the Erdos-Turan slack (as a share of slack) on data and matched random sets.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r3"); sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import load_records, ledger_float, singer2, bose2, cut_at, gaps
from r2_lib import window_series, RULER21
from r3_moments import matched

rec = load_records(); rec[21] = RULER21
rng = np.random.default_rng(1234)

# (1)
print("(1) Conjecture 2' with theta0 = 0.12")
data = [("optimal", rec[k]) for k in range(6, 29) if k in rec] + [("record", rec[k]) for k in sorted(rec) if k >= 29]
for p in (31, 61, 101):
    S, v = singer2(p)
    for lam in [1] + rng.choice([l for l in range(2, v) if math.gcd(l, v) == 1], 5, replace=False).tolist():
        D = sorted(lam * x % v for x in S); data.append(("singer", cut_at(D, v, int(np.argmax(gaps(D, v))))))
rows = []
for fam, A in data:
    k = len(A); N = A[-1] + 1; c = (k - math.sqrt(N)) / N ** 0.25
    if c < 0.5:
        continue
    us = sorted(set(int(round(x * N ** 0.75)) for x in np.linspace(0.5, 2, 9)))
    us = [u for u in us if 2 <= u <= N - 1]
    cm = -1e9; nontriv = False; fl = 1e9
    for u in us:
        L = ledger_float(A, u); el = L["EDGE"] + L["LAG"]
        cm = max(cm, (0.12 * u - el) / math.sqrt(N)); nontriv |= 0.12 * u > math.sqrt(N); fl = min(fl, el / u)
    rows.append(dict(fam=fam, k=k, N=N, c=c, Cmin=cm, nontrivial=nontriv, floor=fl))
for fam in ("optimal", "record", "singer"):
    rr = [r for r in rows if r["fam"] == fam]
    if rr:
        nt = [r for r in rr if r["nontrivial"]]
        print("   %-8s sets with c>=0.5: %3d | non-trivial (0.12u > sqrtN somewhere): %3d (k up to %s) | max C_min %.2f | floor min %.3f | theta0 allowed at C=0: %.3f"
              % (fam, len(rr), len(nt), max([r["k"] for r in nt]) if nt else "-", max(r["Cmin"] for r in rr), min(r["floor"] for r in rr), min(r["floor"] for r in rr)))
recs_big = [r for r in rows if r["fam"] == "record"]
print("   largest record with c >= 0.5: k = %d (c = %.3f, N = %d)" % (max(r["k"] for r in recs_big), [r["c"] for r in recs_big if r["k"] == max(x["k"] for x in recs_big)][0], max(r["N"] for r in recs_big)))

# (2)
print("(2) three-block end lemma: does an interior block bind?")
def slack_rows(A):
    A = np.asarray(sorted(A)); L = int(A[-1]); out = []
    for j in range(1, L // 3):
        C = int(np.sum(A <= j)); Cp = int(np.sum(A >= L - j))
        lo, hi = j + 1, L - j - 1  # interior interval [s, s+j] within [lo, hi]
        if hi - lo < j:
            break
        cs = np.searchsorted(A, np.arange(lo, hi - j + 1), "left"); ce = np.searchsorted(A, np.arange(lo, hi - j + 1) + j, "right")
        b = int((ce - cs).max())
        two = j - (C * (C - 1) // 2 + Cp * (Cp - 1) // 2)
        out.append((j, C, Cp, b, two - b * (b - 1) // 2, two))
    return out
tot = bind = bind_b3 = 0; ex = None; neg = 0
for k in range(6, 12):
    for A in json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k)):
        for (j, C, Cp, b, s3, s2) in slack_rows(A):
            tot += 1; neg += s3 < 0
            if s3 == 0 and b >= 2:
                bind += 1
                if b >= 3:
                    bind_b3 += 1
                    if ex is None:
                        ex = (A, j, C, Cp, b)
print("   enumerated rulers 6..11 marks: %d (ruler, j) readings; lemma violated: %d; third block binding (slack 0, b >= 2): %d; with b >= 3: %d"
      % (tot, neg, bind, bind_b3))
if ex:
    print("   example with b >= 3: ruler %s, j = %d, C = %d, C' = %d, interior block count b = %d" % ex)
for kk in (54, 89, 293):
    A = rec[kk]; sr = slack_rows(A)
    bmax = max(r[3] for r in sr); b2 = sum(1 for r in sr if r[4] == 0 and r[3] >= 2)
    print("   record %d: max interior block count over j <= L/3: %d; binding readings: %d of %d" % (kk, bmax, b2, len(sr)))

# (3)
print("(3) B123 oblique window, once")
A = rec[12]; N = A[-1] + 1; u = 9; s = u
pos = {x: i for i, x in enumerate(range(N))}
Dm = np.array([[1.0 if 0 < y - x < s else 0.0 for y in range(N)] for x in range(N)])
idem = 0.0
for t in (-3, 0, 20, 70):
    P = np.diag([1.0 if t <= x <= t + u - 1 else 0.0 for x in range(N)])
    Q = P + 0.7 * P @ (Dm - Dm.T) @ (np.eye(N) - P)
    idem = max(idem, float(np.abs(Q @ Q - Q).max()))
    one = np.zeros(N); one[A] = 1
    W = window_series(A, u, s, [t]); assert abs(one @ Q @ one - (W[0, 0] + 0.7 * (W[0, 2] - W[0, 1]))) < 1e-9
print("   oblique Q_t idempotent: max |Q^2 - Q| = %.1e; <1_A, Q_t 1_A> = a_t + g F_t checked" % idem)
def gain(B):
    k = len(B); N = B[-1] + 1; u = int(round(math.sqrt(k * N))); T = N + u - 1
    W = window_series(B, u, u, np.arange(-(u - 1), N))
    a, F = W[:, 0], W[:, 2] - W[:, 1]
    T3 = float((a * F).sum()); F2 = float((F * F).sum())
    assert abs(F.sum()) < 1e-9
    L = ledger_float(B, u)
    return (T / u ** 2) * T3 ** 2 / F2 / L["slack"] if L["slack"] > 0 else float("nan"), (T / u ** 2) * T3 ** 2 / F2 / u
for fam, ks in (("optimal", range(10, 29)), ("record", [k for k in sorted(rec) if 29 <= k <= 300][::6])):
    g = [gain(rec[k]) for k in ks if k in rec]
    gr = []
    for k in ks:
        if k in rec:
            B = matched(rec[k], rng); k2 = len(B); N2 = B[-1] + 1; u2 = int(round(math.sqrt(k2 * N2)))
            W = window_series(B, u2, u2, np.arange(-(u2 - 1), N2)); a, F = W[:, 0], W[:, 2] - W[:, 1]
            gr.append((N2 + u2 - 1) / u2 ** 2 * (a * F).sum() ** 2 / (F * F).sum() / u2)
    g = np.array(g)
    print("   %-8s oblique gain at u = sqrt(kN): share of Erdos-Turan slack median %.4f max %.4f | gain/u median %.4f (matched random gain/u median %.4f)"
          % (fam, np.nanmedian(g[:, 0]), np.nanmax(g[:, 0]), np.median(g[:, 1]), np.median(gr)))
json.dump(rows, open("/home/claude/bb/true_r3_break/b3_conj2_out.json", "w"), indent=0)
