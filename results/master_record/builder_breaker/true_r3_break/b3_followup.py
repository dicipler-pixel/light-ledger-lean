# SCRIPT: B3_FOLLOWUP
# The two places where the widened scan found a consistent sign (b3_bargmann_books.log), re-read with each null SEPARATELY
# and with a third null that matches the set's regularity: jittered lattices tuned to the set's Fano factor F at the same u.
#   (a) signed-books share at u = N^(3/4), reach u and 2u  (optima and records sat below their nulls, 0 of 9 above)
#   (b) Bargmann phase coherence |sum Z|/sum|Z| at u = 2N^(3/4), quadratic chirp x0.5, sigma = u/6 (records 0 of 9 above)
# What breaks "a Sidon signal": if the shift vanishes against the matched-F jittered lattices, it is inherited from the
# set's regularity (a pair-level property), not from the Sidon property beyond pairs.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r3"); sys.path.insert(0, "/home/claude/bb/true_r1_break")
sys.path.insert(0, "/home/claude/bb/true_r3_break")
from r3_moments import matched, gshuffle, readings
from brk_lib import load_records
from r2_lib import window_series

rng = np.random.default_rng(909)


def jl(k, N, w):
    g = (N - 1) / (k - 1)
    x = np.arange(k) * g + (rng.random(k) - 0.5) * w * g
    x[0] = 0; x[-1] = N - 1
    x = np.unique(np.clip(np.round(x), 0, N - 1).astype(int))
    while len(x) < k:
        x = np.unique(np.concatenate([x, rng.integers(1, N - 1, k - len(x))]))
    return sorted(x.tolist())


def jl_matched(A, u, n):
    k = len(A); N = A[-1] + 1; F0 = readings(A, u)["F"]
    ws = np.concatenate([np.linspace(0, 3, 13), np.linspace(4, 30, 14)])
    Fw = [np.mean([readings(jl(k, N, w), u)["F"] for _ in range(4)]) for w in ws]
    w = ws[int(np.argmin(np.abs(np.array(Fw) - F0)))]
    return [jl(k, N, w) for _ in range(n)]


def books_share(B, u, s, ts):
    W = window_series(B, u, s, ts, books=True); Em, Ep = W[:, 3].sum(), W[:, 4].sum()
    return (Em - Ep) / (Em + Ep)


def coh(B, u, ts):
    A = np.asarray(B, float); sig = u / 6; c = (u - 1) / 2; S = 0j; M = 0.0
    for t in ts:
        ins = A[(A >= t) & (A <= t + u - 1)] - t
        if len(ins) < 3:
            continue
        p = 0.5 * 120 / u ** 3 * (ins - c) ** 2
        dx = ins[None, :] - ins[:, None]; dp = p[None, :] - p[:, None]; sx = ins[None, :] + ins[:, None]
        G = np.exp(-dx ** 2 / (8 * sig ** 2) - sig ** 2 * dp ** 2 / 2 + 1j * dp * sx / 2)
        U = np.triu(G, 1); Z = np.sum((U @ U) * np.conj(U)); S += Z; M += abs(Z)
    return abs(S) / M


if __name__ == "__main__":
    rec = load_records()
    sets = [("optimal", rec[k]) for k in (12, 14, 16, 18, 20, 22, 24, 27, 28)] + [("record", rec[k]) for k in sorted(rec) if 29 <= k <= 400][::5]
    ND = 8
    res = {}
    for fam, A in sets:
        k = len(A); N = A[-1] + 1
        for lab, u, s, fn in (("books u=N^3/4 reach u", int(round(N ** .75)), int(round(N ** .75)), "b"),
                              ("books u=N^3/4 reach 2u", int(round(N ** .75)), 2 * int(round(N ** .75)), "b"),
                              ("Bargmann coherence u=2N^3/4", min(N - 1, int(round(2 * N ** .75))), None, "c")):
            ts = np.arange(-(u - 1), N, max(1, (N + u) // 150))
            f = (lambda B: books_share(B, u, s, ts)) if fn == "b" else (lambda B: coh(B, u, ts))
            o = f(A)
            for nn, maker in (("random", lambda: [matched(A, rng) for _ in range(ND)]), ("gapshuffle", lambda: [gshuffle(A, rng) for _ in range(ND)]),
                              ("matched-F lattice", lambda: jl_matched(A, u, ND))):
                v = np.array([f(B) for B in maker()])
                res.setdefault((lab, fam, nn), []).append((o - v.mean()) / v.std() if v.std() > 0 else 0.0)
    for key, z in sorted(res.items()):
        z = np.array(z)
        print("%-30s %-8s vs %-18s median z %+.2f  above 0 in %2d of %d" % (key[0], key[1], key[2], np.median(z), (z > 0).sum(), len(z)))
    json.dump({"|".join(k): list(map(float, v)) for k, v in res.items()}, open("/home/claude/bb/true_r3_break/b3_followup_out.json", "w"), indent=0)
