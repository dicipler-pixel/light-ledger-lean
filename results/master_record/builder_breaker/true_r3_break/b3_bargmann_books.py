# SCRIPT: B3_BARGMANN_BOOKS
# Attack on two "failed this way" verdicts of round 3, by widening the setups (the opposite of a kill: try to make them work).
# (1) Bargmann record of window triples (B206/B197): builder's construction (coherent states, closed-form overlaps), now with
#     window lengths u in {sqrt N, N^(3/4), sqrt(kN), 2N^(3/4)}, width sigma in {u/12, u/6, u/3}, chirp strength x0.5, x1, x2,
#     quadratic and cubic chirps. Readings per B206 are the PHASE: arg of the summed invariant (|arg| for the cubic chirp,
#     whose Im is mirror-odd) and the phase coherence |sum Z| / sum |Z|; plus the builder's Re share.
# (2) Signed books E- - E+ (B184) as a share of the budget at u in {sqrt N, N^(3/4), 2N^(3/4)}, reach u and 2u.
# Each reading: median z over sets against 6 matched random + 6 gap-shuffles each. Breaks "no Sidon signal" if some
# configuration gives |median z| > 2 on a family with most sets on one side; multiple testing is reported (number of configs).
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r3"); sys.path.insert(0, "/home/claude/bb/true_r1_break")
from r3_moments import matched, gshuffle
from brk_lib import load_records, singer2, cut_at, gaps
from r2_lib import window_series

rng = np.random.default_rng(808)


def bargmann(A, u, ts, chirp, sigf, kf):
    A = np.asarray(sorted(A), dtype=float)
    sig = u * sigf; c = (u - 1) / 2.0
    S = 0j; M = 0.0
    for t in ts:
        ins = A[(A >= t) & (A <= t + u - 1)] - t
        if len(ins) < 3:
            continue
        p = kf * 120 / u ** 3 * (ins - c) ** 2 if chirp == "quad" else kf * 108 / u ** 4 * (ins - c) ** 3
        dx = ins[None, :] - ins[:, None]; dp = p[None, :] - p[:, None]; sx = ins[None, :] + ins[:, None]
        G = np.exp(-dx ** 2 / (8 * sig ** 2) - sig ** 2 * dp ** 2 / 2 + 1j * dp * sx / 2)
        U = np.triu(G, 1)
        Z = np.sum((U @ U) * np.conj(U))
        S += Z; M += abs(Z)
    if M == 0:
        return dict(arg=0.0, coh=0.0, re=0.0)
    ar = math.atan2(S.imag, S.real)
    return dict(arg=abs(ar) if chirp == "cubic" else ar, coh=abs(S) / M, re=S.real / M)


rec = load_records()
sets = [("optimal", rec[k]) for k in (12, 14, 16, 18, 20, 22, 24, 27, 28)]
sets += [("record", rec[k]) for k in sorted(rec) if 29 <= k <= 300][::10]
for p in (31, 61):
    S, v = singer2(p); sets.append(("singer", cut_at(S, v, int(np.argmax(gaps(S, v))))))
ND = 6
out = {"bargmann": {}, "books": {}}
cfgs = []
for ul in ("sqrtN", "N34", "ustar", "2N34"):
    for sigf, kf in ((1 / 6, 1), (1 / 12, 1), (1 / 3, 1), (1 / 6, 0.5), (1 / 6, 2)):
        for ch in ("quad", "cubic"):
            cfgs.append((ul, sigf, kf, ch))


def uof(ul, A):
    N = A[-1] + 1; k = len(A)
    return max(3, min(N - 1, int(round({"sqrtN": math.sqrt(N), "N34": N ** 0.75, "ustar": math.sqrt(k * N), "2N34": 2 * N ** 0.75}[ul]))))


nulls = {}
for fam, A in sets:
    nulls[id(A)] = [matched(A, rng) for _ in range(ND)] + [gshuffle(A, rng) for _ in range(ND)]
big = []
for cfg in cfgs:
    ul, sigf, kf, ch = cfg
    zs = {}
    for fam, A in sets:
        u = uof(ul, A); N = A[-1] + 1
        ts = np.arange(-(u - 1), N, max(1, (N + u) // 200))
        own = bargmann(A, u, ts, ch, sigf, kf)
        nv = [bargmann(B, u, ts, ch, sigf, kf) for B in nulls[id(A)]]
        for key in ("arg", "coh", "re"):
            v = np.array([x[key] for x in nv])
            if v.std() > 0:
                zs.setdefault((fam, key), []).append((own[key] - v.mean()) / v.std())
    for (fam, key), z in zs.items():
        z = np.array(z); m = float(np.median(z))
        out["bargmann"]["%s|%s|%.3f|%.1f|%s|%s" % (ul, ch, sigf, kf, fam, key)] = [m, int((z > 0).sum()), len(z)]
        big.append((abs(m), ul, ch, sigf, kf, fam, key, m, int((z > 0).sum()), len(z)))
big.sort(reverse=True)
print("(1) Bargmann: %d configurations x 3 readings x 3 families = %d median-z readings" % (len(cfgs), len(big)))
print("    largest |median z|:")
for b in big[:10]:
    print("     u=%-6s %-5s sigma=u*%.3f chirp x%.1f %-8s %-4s median z %+.2f (above 0: %d of %d)" % b[1:])
print("    readings with |median z| > 1: %d of %d; > 2: %d" % (sum(1 for b in big if b[0] > 1), len(big), sum(1 for b in big if b[0] > 2)))

print("(2) Signed books share sum(E- - E+)/sum(E- + E+):")
for ul in ("sqrtN", "N34", "2N34"):
    for sm in (1, 2):
        zs = {}; vals = {}
        for fam, A in sets:
            u = uof(ul, A); N = A[-1] + 1; s = sm * u
            ts = np.arange(-(u - 1), N, max(1, (N + u) // 150))
            def share(B):
                W = window_series(B, u, s, ts, books=True); Em, Ep = W[:, 3].sum(), W[:, 4].sum()
                return (Em - Ep) / (Em + Ep) if Em + Ep > 0 else 0.0
            o = share(A); v = np.array([share(B) for B in nulls[id(A)]])
            if v.std() > 0:
                zs.setdefault(fam, []).append((o - v.mean()) / v.std()); vals.setdefault(fam, []).append(o)
        line = "    u=%-5s reach %du: " % (ul, sm)
        for fam in ("optimal", "record", "singer"):
            if fam in zs:
                z = np.array(zs[fam]); line += "%s share %.2f z median %+.2f (above 0: %d/%d)  " % (fam, np.median(vals[fam]), np.median(z), (z > 0).sum(), len(z))
                out["books"]["%s|%d|%s" % (ul, sm, fam)] = [float(np.median(z)), int((z > 0).sum()), len(z)]
        print(line, flush=True)
json.dump(out, open("/home/claude/bb/true_r3_break/b3_bargmann_books_out.json", "w"), indent=0)
