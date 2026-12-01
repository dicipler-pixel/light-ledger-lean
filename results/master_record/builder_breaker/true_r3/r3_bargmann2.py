# SCRIPT: R3_BARGMANN2
# Re-run of the Bargmann eye with phases of order one (r3_bargmann.py had kappa so small that Re Z / sum|Z| = 0.998), and with
# two chirps:
#   quadratic p(x) = kq (x-c)^2, kq = 120/u^3  -> the triple phase is the triangle's curvature sign: MIRROR-EVEN
#     (reflection flips the area and also reverses the position order of the triple; checked exactly in r3_bargmann.log);
#   cubic     p(x) = kc (x-c)^3, kc = 108/u^4  -> reflection maps (x, p) to (-x, -p), a half turn that keeps the area, while
#     the position order still reverses, so Im Z is MIRROR-ODD (the orientation record of B206).
# Same nulls (20 matched random, 20 gap-shuffles), homometric pair, mirror checks.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1"); sys.path.insert(0, "/home/claude/bb/true_r3")
from wall_lib import exact_optima, load_records, singer, best_cut, dilate, HOMO_R, HOMO_S
from r3_moments import matched, gshuffle

def bargmann(A, u, ts=None, chirp="quad"):
    A = np.asarray(sorted(A), dtype=float); N = int(A[-1]) + 1
    sig = u / 6.0; c = (u - 1) / 2.0
    if ts is None:
        ts = np.arange(-(u - 1), N)
    re = im = mod = 0.0
    for t in ts:
        ins = A[(A >= t) & (A <= t + u - 1)] - t
        if len(ins) < 3:
            continue
        p = 120 / u ** 3 * (ins - c) ** 2 if chirp == "quad" else 108 / u ** 4 * (ins - c) ** 3
        dx = ins[None, :] - ins[:, None]; dp = p[None, :] - p[:, None]; sx = ins[None, :] + ins[:, None]
        G = np.exp(-dx ** 2 / (8 * sig ** 2) - sig ** 2 * dp ** 2 / 2 + 1j * dp * sx / 2)
        U = np.triu(G, 1)
        Z = np.sum((U @ U) * np.conj(U))
        re += Z.real; im += Z.imag; mod += abs(Z)
    return re, im, mod

if __name__ == "__main__":
    rng = np.random.default_rng(41)
    A = exact_optima()[14]; M = sorted(A[-1] - x for x in A)
    for ch in ("quad", "cubic"):
        for u in (9, 20, 37):
            a1 = bargmann(A, u, chirp=ch); a2 = bargmann(M, u, chirp=ch)
            print("%-5s mirror u=%2d: Re %.6f vs %.6f | Im %+.6f vs %+.6f | phase share Im/sum|Z| %.3f" % (ch, u, a1[0], a2[0], a1[1], a2[1], a1[1] / a1[2]))
        sR = sI = 0
        for u in range(4, 32):
            x1 = bargmann(HOMO_R, u, chirp=ch); x2 = bargmann(HOMO_S, u, chirp=ch)
            sR += abs(x1[0] - x2[0]) > 1e-9; sI += abs(abs(x1[1]) - abs(x2[1])) > 1e-9
        print("%-5s homometric u=4..31: Re separates %d/28, |Im| separates %d/28" % (ch, sR, sI))
    sets = [("optimal", k, A) for k, A in exact_optima().items() if k >= 12]
    recs = [(k, A) for k, L, A in load_records() if 29 <= k <= 300]
    sets += [("record", k, A) for k, A in recs[::3]]
    for q in (31, 61):
        S, v = singer(q)
        for lam in [1] + rng.choice([l for l in range(2, v) if math.gcd(l, v) == 1], 2, replace=False).tolist():
            sets.append(("singer", q + 1, best_cut(dilate(S, v, int(lam)), v)))
    out = []
    for fam, k, A in sets:
        N = A[-1] + 1; u = int(round(math.sqrt(k * N)))
        ts = np.arange(-(u - 1), N, max(1, (N + u) // 400))
        nulls = {"random": [matched(A, rng) for _ in range(20)], "gapshuffle": [gshuffle(A, rng) for _ in range(20)]}
        row = dict(fam=fam, k=k, N=N, u=u)
        for ch in ("quad", "cubic"):
            b = bargmann(A, u, ts, ch); nz = b[2] or 1
            own = {"Re": b[0] / nz, "Im": b[1] / nz, "absIm": abs(b[1]) / nz}
            row.update({"%s_%s" % (ch, kk): v for kk, v in own.items()})
            for nn, L in nulls.items():
                vals = {"Re": [], "absIm": []}
                for B in L:
                    bb = bargmann(B, u, ts, ch); nb = bb[2] or 1
                    vals["Re"].append(bb[0] / nb); vals["absIm"].append(abs(bb[1]) / nb)
                for kk, v in vals.items():
                    v = np.array(v)
                    if v.std() > 0:
                        row["z_%s_%s_%s" % (ch, kk, nn)] = float((own[kk] - v.mean()) / v.std())
        out.append(row)
    json.dump(out, open("/home/claude/bb/true_r3/r3_bargmann2_out.json", "w"), indent=0)
    print("\nmedian z against 20 nulls (share z<-2 / z>+2), u = sqrt(kN)")
    for fam in ("optimal", "record", "singer"):
        rr = [r for r in out if r["fam"] == fam]
        line = "%-8s n=%2d" % (fam, len(rr))
        for ch in ("quad", "cubic"):
            for kk in ("Re", "absIm"):
                for nn in ("random", "gapshuffle"):
                    z = np.array([r.get("z_%s_%s_%s" % (ch, kk, nn), np.nan) for r in rr]); z = z[~np.isnan(z)]
                    line += " | %s %s/%s %+.1f (%.0f%%/%.0f%%)" % (ch, kk, nn[:4], np.median(z), 100 * np.mean(z < -2), 100 * np.mean(z > 2))
        print(line)
        print("          medians: quad Re %.3f Im %+.3f | cubic Re %.3f Im %+.3f" % tuple(np.median([r[x] for r in rr]) for x in ("quad_Re", "quad_Im", "cubic_Re", "cubic_Im")))
