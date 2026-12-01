# SCRIPT: BRK2_EXACT
# Breaker, round 2: independent re-derivation checks with my own code (not r2_lib):
#  (1) the signed-flow triple formula, brute force window by window, s < u, s = u, s > u (including s > 2u);
#  (2) the record event law E_{k+1} - E_k = 2k + 1 - g_new on every nested pair, nesting found by my own test;
#  (3) the shortest-window end law on my own Singer sets (builder-independent construction) incl. prime-power-free cases;
#  (4) the Sidon end lemma per wall, on my sets, with h(n) from A003022;
#  (5) the short-lag claim for Bose and Ruzsa cuts: is LAG(ceil(sqrt N)) = 0?
import sys, math, json, itertools
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import singer, bose, best_cut, dilate, load_records, exact_optima, is_sidon, HOMO_R, HOMO_S, A003022

rng = np.random.default_rng(11)
out = {}

# ---------- (1) triple formula ----------
def brute(A, u, s):
    A = sorted(A); N = A[-1] + 1
    R = L = 0; SF = 0
    for t in range(-(u - 1) - 3 * s, N + 3 * s):  # deliberately wider than the window range
        ins = [x for x in A if t <= x <= t + u - 1]
        a = len(ins)
        wr = sum(1 for x in ins for y in A if y > t + u - 1 and y - x < s)
        wl = sum(1 for x in ins for y in A if y < t and x - y < s)
        R += a * wr; L += a * wl; SF += wr - wl
    return R, L, SF

def formula(A, u, s):
    R = L = 0
    for x, y, z in itertools.product(A, A, A):
        if y > x and y - x < s:
            c = min(u - abs(x - z), y - max(x, z)); R += max(c, 0)
        if y < x and x - y < s:
            c = min(u - abs(x - z), min(x, z) - y); L += max(c, 0)
    return R, L

sets = [HOMO_R, HOMO_S] + [exact_optima()[k] for k in (7, 10, 13)] + [best_cut(*singer(7))]
ok = tot = flips = nz = 0; sumF0 = True
for A in sets:
    N = A[-1] + 1
    for u in (2, 3, 5, 9, int(N ** 0.5), N // 2, N - 1):
        for s in sorted({max(1, u // 3), u, u + 1, 2 * u + 3}):
            Rb, Lb, SF = brute(A, u, s); Rf, Lf = formula(A, u, s)
            tot += 1; ok += (Rb, Lb) == (Rf, Lf); sumF0 &= SF == 0
            M = sorted(A[-1] - x for x in A)
            Rm, Lm = formula(M, u, s)
            if Rf != Lf:
                nz += 1; flips += (Rm - Lm) == -(Rf - Lf)
out["triple"] = dict(cases=tot, match=ok, sumF_zero_all=bool(sumF0), nonzero=nz, mirror_flip=flips)
print("triple formula: %d/%d match; sum_t F = 0 in all: %s; T3 nonzero %d, flips under mirror %d" % (ok, tot, sumF0, nz, flips))

# ---------- (2) record event law ----------
rec = {k: A for k, L, A in load_records()}
def nested(Asmall, Abig):
    """is Asmall (k marks) a translate of k consecutive marks of Abig (k+1 marks), directly or after reflection?"""
    k = len(Asmall)
    for B in (Abig, sorted(Abig[-1] - x for x in Abig)):
        for off in (0, 1):
            w = B[off:off + k]
            if [x - w[0] for x in w] == list(Asmall):
                return True, (B[k] - B[k - 1]) if off == 0 else (B[1] - B[0])
    return False, None
ks = sorted(rec); npairs = nn = law = 0; events = []
for k in ks:
    if k + 1 in rec:
        npairs += 1
        ok_, g = nested(rec[k], rec[k + 1])
        if ok_:
            nn += 1
            Ek = k * k - (rec[k][-1] + 1); Ek1 = (k + 1) ** 2 - (rec[k + 1][-1] + 1)
            law += (Ek1 - Ek) == 2 * k + 1 - g
            events.append(dict(k=k, g=g, ratio=g / (2 * k + 1), Nk=rec[k][-1] + 1))
out["event_law"] = dict(consecutive_pairs=npairs, nested=nn, law_holds=law)
print("record event law: %d consecutive pairs, %d nested, law holds %d/%d" % (npairs, nn, law, nn))
json.dump(events, open("/home/claude/bb/true_r2_break/nested_steps.json", "w"))

# ---------- (3) shortest-window end law ----------
viol = cnt = 0
for q in (13, 31, 47):
    S, v = singer(q)
    units = [l for l in range(1, v) if math.gcd(l, v) == 1]
    for lam in rng.choice(units, 15, replace=False):
        D = sorted(int(lam) * x % v for x in S); n = len(D)
        D3 = np.array(D + [x + v for x in D] + [x + 2 * v for x in D])
        for kp in (n // 2, int(0.8 * n), n - 2):
            sp = D3[n + kp - 1:2 * n + kp - 1] - D3[n:2 * n]
            i = n + int(np.argmin(sp)); e = i + kp - 1
            for j in range(1, n - kp + 1):
                cnt += 2
                viol += (D3[e + j] - D3[e]) < (D3[i + j] - D3[i])
                viol += (D3[i] - D3[i - j]) < (D3[e] - D3[e - j])
out["end_law"] = dict(inequalities=cnt, violations=int(viol))
print("shortest-window end law: %d inequalities, %d violations" % (cnt, viol))

# ---------- (4) end lemma ----------
G = dict(A003022); G[1] = 0
def h(n):
    return max(k for k, L in G.items() if L <= n - 1) if n <= 586 else math.sqrt(n) + n ** 0.25 + 1
def end_terms(A, u):
    A = sorted(A); k = len(A); N = A[-1] + 1; T = N + u - 1; ab = k * u / T
    Aa = np.array(A); L = A[-1]
    C = np.array([np.sum(Aa <= j) for j in range(u - 1)]); Cp = np.array([np.sum(Aa >= L - j) for j in range(u - 1)])
    EL = T / u ** 2 * np.sum((C - ab) ** 2); ER = T / u ** 2 * np.sum((Cp - ab) ** 2)
    bound = T / u ** 2 * sum(max(ab - h(j + 1), 0) ** 2 for j in range(u - 1))
    return EL, ER, bound
rmin = 1e9; viol = 0; n_ = 0
mysets = [exact_optima()[k] for k in range(6, 29)] + [A for k, L, A in load_records() if 29 <= k <= 400]
for q in (31, 61):
    S, v = singer(q)
    for lam in rng.choice([l for l in range(1, v) if math.gcd(l, v) == 1], 10, replace=False):
        mysets.append(best_cut(dilate(S, v, int(lam)), v))
for A in mysets:
    N = A[-1] + 1
    for u in sorted({int(N ** 0.75 / 2), int(N ** 0.75), int(min(N - 1, 2 * N ** 0.75))}):
        if u < 2:
            continue
        EL, ER, b = end_terms(A, u); n_ += 1
        if b > 0:
            rmin = min(rmin, EL / b, ER / b); viol += (EL < b - 1e-9) + (ER < b - 1e-9)
out["end_lemma"] = dict(readings=n_, violations=int(viol), min_ratio=rmin)
print("end lemma: %d readings, %d violations, min wall/bound %.2f" % (n_, viol, rmin))

# ---------- (5) short lags of Bose and Ruzsa cuts ----------
def lag_unused_weight(A, u):
    A = np.array(sorted(A)); used = np.zeros(u + 1, bool)
    for i in range(len(A)):
        d = A[i + 1:] - A[i]; d = d[d < u]; used[d] = True
    return sum((u - d) for d in range(1, u) if not used[d])
def ruzsa(p):
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // r, p) != 1 for r in range(2, p) if (p - 1) % r == 0 and all(r % f for f in range(2, int(r ** .5) + 1))))
    m = p * (p - 1)
    R = sorted({(p * i + (p - 1) * pow(g, i, p)) % m for i in range(1, p)})
    return R, m
sl = []
for q in (31, 61, 101):
    B, m = bose(q); A = best_cut(B, m); N = A[-1] + 1; u = math.ceil(math.sqrt(N))
    sl.append(("bose", q, N, u, lag_unused_weight(A, u)))
    R, m = ruzsa(q); assert is_sidon(R)
    for lam in (1, 7, 11):
        if math.gcd(lam, m) == 1:
            Rl = sorted(lam * x % m for x in R); A = best_cut(Rl, m); N = A[-1] + 1; u = math.ceil(math.sqrt(N))
            sl.append(("ruzsa_x%d" % lam, q, N, u, lag_unused_weight(A, u)))
out["short_lags"] = sl
for r in sl:
    print("  %-10s q=%3d N=%6d u=%4d  unused-lag weight Delta(u)=%d  (LAG=2T*Delta/u^2=%.1f, /N=%.4f)" % (r[0], r[1], r[2], r[3], r[4], 2 * (r[2] + r[3] - 1) * r[4] / r[3] ** 2, 2 * (r[2] + r[3] - 1) * r[4] / r[3] ** 2 / r[2]))
json.dump(out, open("/home/claude/bb/true_r2_break/brk2_exact_out.json", "w"), indent=1, default=str)
