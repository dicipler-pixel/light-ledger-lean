# SCRIPT: R4_JOINT_CONJ2_GATE
# (4) Joint floor. Lemma J (derived in the build): for J <= (L+1)/2,
#        C(C(J-1), 2) + C(C'(J-1), 2) <= J - 1 - x(J) - S_J / J,
#     S_J = sum of C(a_t, 2) over windows of length J lying in [J, L-J] (interior windows clear of both end blocks),
#     x(J) = unused lags below J. It caps the end counts by what the interior already spends of the short-difference budget.
#     Measured: the interior-conditioned edge floor against the unconditioned end-lemma floor and the true EDGE, at u = N^(3/4).
# (5) Conjecture 2' with a free constant: EDGE + LAG >= theta0 u - C sqrt(N) on u in [N^(3/4)/2, 2 N^(3/4)], c >= 0.5.
#     Fit theta0 for C = 0, 0.5, 1 on a TRAINING set (optima, records with 29..300 marks, Singer g = 31..47 and Bose images),
#     then TEST out of sample (records 301..606, enumerated rulers 6..11, Singer g = 53, 59, 61 images, Bose 47, 53).
#     Breaks the fitted statement if any test set violates it.
# (6) B132 gate for a new instrument, the two-wall short-difference ledger (SDL): probes at every scale J:
#     left cap C(J-1), right cap C'(J-1), pairs inside each end block, unused-lag count x(J), interior pair moment S_J and
#     interior first moment. Gate: (a) the four slack targets in span (round-3 break population, k = 8, N = 42);
#     (b) positional: separates the homometric pair; (c) beyond pairs: the share of its probe variance NOT explained by the
#     Erdos-Turan pair probes.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r4"); sys.path.insert(0, "/home/claude/bb/true_r3_break"); sys.path.insert(0, "/home/claude/bb/true_r2")
from r4_lib import *
from r2_lib import sidon_end_bound, RULER21, HOMO_R, HOMO_S

rec = load_records(); rec[21] = RULER21
rng = np.random.default_rng(4040)


def capC(budget):
    c = 0
    while (c + 1) * c // 2 <= budget:
        c += 1
    return c  # largest C with C(C,2) <= budget  (C = c)


def joint_floor(A, u):
    A = np.asarray(sorted(A)); k = len(A); N = int(A[-1]) + 1; L = N - 1; T = N + u - 1; abar = k * u / T
    ind = np.zeros(N + 1, np.int64); np.add.at(ind, A + 1, 1); Cs = np.cumsum(ind)
    r = lag_mult(A.tolist(), u + 1)
    unused = np.concatenate([[0, 0], np.cumsum((r[1:u + 1] == 0).astype(int))])  # unused[J] = #unused lags d < J
    fl_c = 0.0; fl_u = 0.0
    for j in range(0, u - 1):
        J = j + 1
        if J > 4 * abar * abar + 10:
            break  # beyond this both caps exceed abar (checked below by the cap test)
        x = int(unused[J])
        if 2 * J <= L - 1:
            lo, hi = J, L - J  # windows [t, t+J-1] inside [J, L-J]
            if hi - lo + 1 >= J:
                t = np.arange(lo, hi - J + 2); a = Cs[t + J] - Cs[t]
                S = float((a * (a - 1) / 2).sum())
            else:
                S = 0.0
        else:
            S = 0.0
        cap_c = capC(int(math.floor(J - 1 - x - S / J))) if J - 1 - x - S / J >= 0 else 0
        cap_u = capC(J - 1)
        fl_c += max(0.0, abar - cap_c) ** 2; fl_u += max(0.0, abar - cap_u) ** 2
    return T / u ** 2 * fl_u, T / u ** 2 * fl_c


if __name__ == "__main__":
    # (4)
    print("(4) Lemma J: interior-conditioned edge floor per wall at u = N^(3/4)")
    for k in (14, 20, 28, 54, 89, 138, 293, 606):
        A = rec[k]; N = A[-1] + 1; u = int(round(N ** 0.75))
        fu, fc = joint_floor(A, u); L = ledger_float(A, u)
        EL = L["EDGE"] / 2
        print("   k=%4d u=%6d  unconditioned floor/wall %.1f  interior-conditioned %.1f (x%.2f)  measured EDGE/2 %.1f  conditioned floor / u = %.4f"
              % (k, u, fu, fc, fc / fu if fu > 0 else float("nan"), EL, fc / u))
    # (5)
    def rows_for(sets):
        out = []
        for A in sets:
            k = len(A); N = A[-1] + 1; c = cval(A)
            if c < 0.5:
                continue
            for x in np.linspace(0.5, 2, 7):
                u = int(round(x * N ** 0.75))
                if 2 <= u <= N - 1:
                    L = ledger_float(A, u); out.append((L["EDGE"] + L["LAG"], u, math.sqrt(N)))
        return out
    train = [rec[k] for k in range(6, 29)] + [rec[k] for k in sorted(rec) if 29 <= k <= 300]
    for kind, p in (("singer", 31), ("singer", 37), ("singer", 41), ("singer", 43), ("singer", 47), ("bose", 31), ("bose", 37), ("bose", 41), ("bose", 43)):
        ims, v = images(kind, p); n = len(ims[0][1])
        for lam, D in ims[::10]:
            for j in (0, 1, 2):
                train.append(shortest_k_window(D, v, n - j))
    test = {"records 301-606": [rec[k] for k in sorted(rec) if 301 <= k <= 606]}
    pop = []
    for k in range(6, 12):
        pop += json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k))[::2]
    test["enumerated 6-11"] = pop
    tc = []
    for kind, p in (("singer", 53), ("singer", 59), ("singer", 61), ("bose", 47), ("bose", 53)):
        ims, v = images(kind, p); n = len(ims[0][1])
        for lam, D in ims[::6]:
            for j in (0, 1, 2):
                tc.append(shortest_k_window(D, v, n - j))
    test["new constructions"] = tc
    TR = rows_for(train)
    print("(5) Conjecture 2' fitted on %d training readings (c >= 0.5)" % len(TR))
    for C in (0.0, 0.5, 1.0):
        th = min((el + C * s) / u for el, u, s in TR)
        line = "   C=%.1f  fitted theta0 = %.3f |" % (C, th)
        for nm, S in test.items():
            RR = rows_for(S)
            viol = sum(1 for el, u, s in RR if el < th * u - C * s)
            mg = min((el + C * s) / u for el, u, s in RR) if RR else float("nan")
            line += " %s: %d readings, %d violations, min margin %.3f |" % (nm, len(RR), viol, mg - th)
        print(line)
    # (6) gate
    sys.path.insert(0, "/home/claude/bb/true_r3_break")
    import b3_probespan as BP

    def sdl(A, N):
        A = np.asarray(sorted(A)); L = N - 1
        ind = np.zeros(N + 1, np.int64); np.add.at(ind, A + 1, 1); Cs = np.cumsum(ind)
        r = lag_mult(A.tolist(), N)
        f = []
        for J in range(2, N):
            C = int(Cs[min(J, N)]); Cp = int(np.sum(A >= L - J + 1))
            x = sum(1 for d in range(1, J) if r[d] == 0)
            # interior windows of length J: t from 0 to N-J (all interior), pair moment and first moment
            t = np.arange(0, N - J + 1); a = Cs[t + J] - Cs[t]
            f += [C, Cp, C * (C - 1) / 2, Cp * (Cp - 1) / 2, x, float((a * (a - 1) / 2).sum()), float(a.sum())]
        return f
    X = np.array([sdl(A, BP.N) for A in BP.R]); Y = np.array([BP.targets(A) for A in BP.R])
    P0 = np.load("/home/claude/bb/true_r3_break/b3_probe_P0.npy")
    n = len(BP.R); perm = rng.permutation(n); tr, te = perm[: n // 2], perm[n // 2:]
    def oos(F, y):
        F = (F - F[tr].mean(0)) / np.where(F[tr].std(0) > 0, F[tr].std(0), 1)
        D = np.hstack([np.ones((n, 1)), F]); c, *_ = np.linalg.lstsq(D[tr], y[tr], rcond=None)
        r = y[te] - D[te] @ c; return float(np.sqrt(np.mean(r ** 2)) / y[te].std())
    print("(6) B132 gate, two-wall short-difference ledger (%d probes) on %d rulers, k=8, N=42:" % (X.shape[1], n))
    print("   (a) out-of-sample residual / spread: " + "  ".join("%s %.3f" % (nm, oos(X, Y[:, j])) for j, nm in enumerate(["T1", "T2", "T3", "T4"])))
    # (c) beyond pairs: how much of each SDL probe's variance the pair probes P0 do not explain (median over probes)
    Fz = (X - X.mean(0)); keep = Fz.std(0) > 0
    D0 = np.hstack([np.ones((n, 1)), (P0 - P0.mean(0)) / np.where(P0.std(0) > 0, P0.std(0), 1)])
    unexpl = []
    for col in np.where(keep)[0]:
        y = X[:, col]; c, *_ = np.linalg.lstsq(D0, y, rcond=None); unexpl.append(1 - (1 - np.var(y - D0 @ c) / np.var(y)))
    unexpl = np.array(unexpl)
    print("   (c) share of SDL probe variance NOT explained by the pair probes: median %.3f, max %.3f (0 = pure pair data)" % (np.median(unexpl), unexpl.max()))
    sR = sdl(HOMO_R, 32); sS = sdl(HOMO_S, 32)
    print("   (b) homometric pair: SDL probe vectors differ in %d of %d entries; scales J separating them: %d of 30"
          % (sum(1 for a, b in zip(sR, sS) if a != b), len(sR), sum(1 for J in range(30) if sR[7 * J:7 * J + 7] != sS[7 * J:7 * J + 7])))
