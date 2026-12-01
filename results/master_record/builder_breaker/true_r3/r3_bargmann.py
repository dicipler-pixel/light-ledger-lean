# SCRIPT: R3_BARGMANN
# Two eyes asked for from Jeromie Beasley's atlas cards:
# (1) B206/B197 — the Bargmann (cubic) record of mark triples. Inside each window I_t, mark a gets a coherent state
#     |a> = Gaussian wave packet at window-relative position x = a - t, width sigma = u/6, momentum p(x) = kappa (x - c)^2,
#     c = (u-1)/2, kappa = 4 pi / u^3 (a centred quadratic chirp, so the mirror x -> u-1-x keeps |dp| and reverses position).
#     Closed-form overlap (continuum states, so every Gram matrix is positive semidefinite):
#       <a|b> = exp(-(xb-xa)^2/(8 sigma^2) - sigma^2 dp^2/2 + i dp (xa+xb)/2),  dp = p(xb) - p(xa).
#     Per window: Z_t = sum over position-ordered triples a<b<c inside of <a|b><b|c><c|a> = Tr(P_a P_b P_c).
#     Pairs alone cannot fix it (B206). The phase is a triangle area in the (position, momentum) plane: it flips in the
#     mirror (orientation); Re Z is mirror-even. Readings: Re sum Z, Im sum Z, sum |Z_t|, all over windows.
# (2) B184 — the signed book difference E_minus - E_plus = 2 Tr(X^2) (X = A_K H_K for the wall operator K), the indefinite
#     trace form, at reach s = u and 2u (at s <= u/2 the plus book is empty, so the difference is just E_minus).
# Nulls: 20 matched random sets, 20 gap-shuffles, mirror (identity/sign checks), homometric pair.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r1"); sys.path.insert(0, "/home/claude/bb/true_r3")
from r2_lib import window_series
from wall_lib import exact_optima, load_records, singer, best_cut, dilate, HOMO_R, HOMO_S
from r3_moments import matched, gshuffle

def bargmann(A, u, ts=None):
    A = np.asarray(sorted(A), dtype=float); N = int(A[-1]) + 1
    sig = u / 6.0; kap = 4 * np.pi / u ** 3; c = (u - 1) / 2.0
    if ts is None:
        ts = np.arange(-(u - 1), N)
    re = im = mod = 0.0
    for t in ts:
        ins = A[(A >= t) & (A <= t + u - 1)] - t
        if len(ins) < 3:
            continue
        p = kap * (ins - c) ** 2
        dx = ins[None, :] - ins[:, None]; dp = p[None, :] - p[:, None]; sx = ins[None, :] + ins[:, None]
        G = np.exp(-dx ** 2 / (8 * sig ** 2) - sig ** 2 * dp ** 2 / 2 + 1j * dp * sx / 2)
        U = np.triu(G, 1)
        Z = np.sum((U @ U) * np.conj(U))
        re += Z.real; im += Z.imag; mod += abs(Z)
    return re, im, mod

def books_signed(A, u, s, ts):
    ws = window_series(A, u, s, ts, books=True)
    a, Em, Ep = ws[:, 0], ws[:, 3], ws[:, 4]
    S = Em - Ep
    tot = (Em + Ep).sum()
    return float(S.sum() / tot) if tot > 0 else float("nan"), a, S

if __name__ == "__main__":
    rng = np.random.default_rng(31)
    # identities: Bargmann mirror parity; homometric separation
    A = exact_optima()[14]; M = sorted(A[-1] - x for x in A)
    for u in (9, 20, 37):
        r1, i1, m1 = bargmann(A, u); r2, i2, m2 = bargmann(M, u)
        print("mirror check u=%d: Re %.6f vs %.6f, Im %.6f vs %.6f, sum|Z| %.6f vs %.6f" % (u, r1, r2, i1, i2, m1, m2))
    sepR = sepI = 0
    for u in range(4, 32):
        a1 = bargmann(HOMO_R, u); a2 = bargmann(HOMO_S, u)
        sepR += abs(a1[0] - a2[0]) > 1e-9; sepI += abs(a1[1] - a2[1]) > 1e-9
    print("homometric pair u=4..31: Re sum Z separates at %d of 28, Im sum Z at %d of 28" % (sepR, sepI))
    # B184 identity check on random K
    H = rng.normal(size=(6, 6)); K = H.copy()
    Hk = (K + K.T) / 2; Ak = (K - K.T) / 2
    Em = np.sum((K @ K.T - K.T @ K) ** 2) / 8; Ep = np.sum((K @ K - K.T @ K.T) ** 2) / 8
    print("B184 identity: E_minus - E_plus = %.10f ; 2 Tr((A_K H_K)^2) = %.10f" % (Em - Ep, 2 * np.trace((Ak @ Hk) @ (Ak @ Hk))))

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
        ts = np.arange(-(u - 1), N, max(1, (N + u) // 500))
        nulls = {"random": [matched(A, rng) for _ in range(20)], "gapshuffle": [gshuffle(A, rng) for _ in range(20)]}
        row = dict(fam=fam, k=k, N=N, u=u)
        b = bargmann(A, u, ts); norm = b[2] if b[2] > 0 else 1
        row.update(ReZ=b[0] / norm, ImZ=b[1] / norm)
        sg = {s_: books_signed(A, u, s_, ts)[0] for s_ in (u, 2 * u)}
        row.update(signed_u=sg[u], signed_2u=sg[2 * u])
        for nn, L in nulls.items():
            vals = {"ReZ": [], "absImZ": [], "signed_u": [], "signed_2u": []}
            for B in L:
                bb = bargmann(B, u, ts); nb = bb[2] if bb[2] > 0 else 1
                vals["ReZ"].append(bb[0] / nb); vals["absImZ"].append(abs(bb[1]) / nb)
                vals["signed_u"].append(books_signed(B, u, u, ts)[0]); vals["signed_2u"].append(books_signed(B, u, 2 * u, ts)[0])
            own = {"ReZ": row["ReZ"], "absImZ": abs(row["ImZ"]), "signed_u": row["signed_u"], "signed_2u": row["signed_2u"]}
            for key, v in vals.items():
                v = np.array(v, float); v = v[~np.isnan(v)]
                if len(v) > 2 and v.std() > 0:
                    row["z_%s_%s" % (key, nn)] = float((own[key] - v.mean()) / v.std())
        out.append(row)
    json.dump(out, open("/home/claude/bb/true_r3/r3_bargmann_out.json", "w"), indent=0)
    print("\nmedian z against 20 nulls (share z<-2 / z>+2), u = sqrt(kN)")
    for fam in ("optimal", "record", "singer"):
        rr = [r for r in out if r["fam"] == fam]
        line = "%-8s n=%2d" % (fam, len(rr))
        for key in ("ReZ", "absImZ", "signed_u", "signed_2u"):
            for nn in ("random", "gapshuffle"):
                z = np.array([r.get("z_%s_%s" % (key, nn), np.nan) for r in rr]); z = z[~np.isnan(z)]
                if len(z):
                    line += " | %s/%s %+.1f (%.0f%%/%.0f%%)" % (key, nn[:4], np.median(z), 100 * np.mean(z < -2), 100 * np.mean(z > 2))
        print(line)
        print("          median values: Re Z/sum|Z| %.3f, Im Z/sum|Z| %+.3f, signed books share at s=u %+.3f, s=2u %+.3f" % (
            np.median([r["ReZ"] for r in rr]), np.median([r["ImZ"] for r in rr]), np.nanmedian([r["signed_u"] for r in rr]), np.nanmedian([r["signed_2u"] for r in rr])))
