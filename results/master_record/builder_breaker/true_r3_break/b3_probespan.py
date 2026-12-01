# SCRIPT: B3_PROBESPAN
# Atlas B132 probe-span test on every round-3 instrument: is the TARGET functional in the span of the instrument's probes,
# or does an invisible perturbation exist?
# Setting: one population of real Sidon sets with the same k and N (all Golomb rulers of 8 marks and length 42, from the
# round-1 break enumeration; a random 400 of the 2,204), so E = k^2 - N is fixed and the targets are the slack pieces
# that the round-3 conjectures need:
#   T1 = LAG(ceil sqrt N)             (short-lag lemma)
#   T2 = EDGE + LAG at u = N^(3/4)    (Conjecture 2')
#   T3 = INTERIOR at u = sqrt(kN)     (Conjecture 1 shape)
#   T4 = EDGE at u = N^(3/4)          (outer wall alone)
# Probes of each instrument = its readings at EVERY window length u = 2..N-1:
#   P0 pair      sum_t a_t^2 over all windows (the Erdos-Turan probe; blind)
#   P1 moments   interior m2, m3, m4 (round 3, section 2)
#   P2 arrow     depth-1 push R and pull L sums, reach u, beta = 1 (round 3, section 3)
#   P3 Bargmann  Re and Im of the summed invariant, quadratic and cubic chirp, sigma = u/6 (round 3, section 2.5)
#   P4 books     sum E-, sum E+ at reach u (round 3, signed books)
#   P5 signed    T3 = sum_t a_t (WR - WL) at reach u (the triple formula of round 2; the oblique-window term)
# Test: least-squares fit target = c0 + probes.c on half of the rulers; out-of-sample residual / target spread on the other
# half (0 means the target is a linear function of the probes on real rulers = in the span; near 1 means invisible).
# Exact witness: pairs of rulers with IDENTICAL probe vectors (to 1e-9) but different targets (realised invisible perturbations).
# Usage: python3 b3_probespan.py FEATURE  (computes one probe family and saves it), then  python3 b3_probespan.py COMBINE
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r3"); sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import ledger_float, counts
DIR = "/home/claude/bb/true_r3_break/"
R = json.load(open("/home/claude/bb/true_r1_break/rulers_k8.json"))
R = [A for A in R if A[-1] == 41]
rng = np.random.default_rng(132)
idx = rng.choice(len(R), min(400, len(R)), replace=False)
R = [R[int(i)] for i in sorted(idx)]
N = 42; k = 8
US = list(range(2, N))


def targets(A):
    u0 = math.isqrt(N - 1) + 1; u34 = int(round(N ** 0.75)); us = int(round(math.sqrt(k * N)))
    L0 = ledger_float(A, u0); L1 = ledger_float(A, u34); L2 = ledger_float(A, us)
    return [L0["LAG"], L1["EDGE"] + L1["LAG"], L2["INT"], L1["EDGE"]]


def feat(A, fam):
    f = []
    for u in US:
        if fam == "P0":
            _, a = counts(A, N, u); f.append(float((a * a).sum()))
        elif fam == "P1":
            from r3_moments import readings
            r = readings(A, u); f += [r["m2"], r["m3"], r["m4"]]
        elif fam == "P2":
            from r2_lib import feedback
            Rr, Ll, _ = feedback(A, u, u, 1, beta=1.0); f += [float(Rr[1]), float(Ll[1])]
        elif fam in ("P4", "P5"):
            from r2_lib import window_series
            ts = np.arange(-(u - 1), N)
            W = window_series(A, u, u, ts, books=(fam == "P4"))
            if fam == "P4":
                f += [float(W[:, 3].sum()), float(W[:, 4].sum())]
            else:
                f.append(float((W[:, 0] * (W[:, 2] - W[:, 1])).sum()))
    return f


def bargmann_feat(A):
    Aa = np.asarray(A, float); f = []
    for u in US:
        sig = u / 6.0; c = (u - 1) / 2.0
        for ch in ("quad", "cubic"):
            S = 0j
            for t in range(-(u - 1), N):
                ins = Aa[(Aa >= t) & (Aa <= t + u - 1)] - t
                if len(ins) < 3:
                    continue
                p = 120 / u ** 3 * (ins - c) ** 2 if ch == "quad" else 108 / u ** 4 * (ins - c) ** 3
                dx = ins[None, :] - ins[:, None]; dp = p[None, :] - p[:, None]; sx = ins[None, :] + ins[:, None]
                G = np.exp(-dx ** 2 / (8 * sig ** 2) - sig ** 2 * dp ** 2 / 2 + 1j * dp * sx / 2)
                U = np.triu(G, 1); S += np.sum((U @ U) * np.conj(U))
            f += [S.real, S.imag]
    return f


if __name__ == "__main__":
    what = sys.argv[1]
    if what != "COMBINE":
        X = np.array([bargmann_feat(A) if what == "P3" else feat(A, what) for A in R])
        np.save(DIR + "b3_probe_%s.npy" % what, X)
        print(what, X.shape)
        sys.exit()
    Y = np.array([targets(A) for A in R])
    names = ["T1 LAG(sqrtN)", "T2 EDGE+LAG @N^3/4", "T3 INTERIOR @sqrt(kN)", "T4 EDGE @N^3/4"]
    fams = ["P0", "P1", "P2", "P3", "P4", "P5"]
    X = {f: np.load(DIR + "b3_probe_%s.npy" % f) for f in fams}
    X["P0+P2"] = np.hstack([X["P0"], X["P2"]]); X["P0+P5"] = np.hstack([X["P0"], X["P5"]]); X["P0+P3"] = np.hstack([X["P0"], X["P3"]])
    X["all"] = np.hstack([X[f] for f in fams])
    n = len(R); perm = rng.permutation(n); tr, te = perm[: n // 2], perm[n // 2:]
    print("population: %d Golomb rulers, k = %d, N = %d (same E); probes at u = 2..%d" % (n, k, N, N - 1))
    print("target spreads (std): " + ", ".join("%s %.3f" % (nm, Y[:, j].std()) for j, nm in enumerate(names)))
    res = {}
    for fam, F in X.items():
        F = (F - F[tr].mean(0)) / np.where(F[tr].std(0) > 0, F[tr].std(0), 1)
        D = np.hstack([np.ones((n, 1)), F])
        line = "%-6s %4d probes, rank %3d | out-of-sample residual / spread: " % (fam, F.shape[1], np.linalg.matrix_rank(D[tr]))
        for j, nm in enumerate(names):
            c, *_ = np.linalg.lstsq(D[tr], Y[tr, j], rcond=None)
            r = Y[te, j] - D[te] @ c
            v = float(np.sqrt(np.mean(r ** 2)) / Y[te, j].std()) if Y[te, j].std() > 0 else 0.0
            res["%s|%s" % (fam, nm)] = v
            line += "%s %.3f  " % (nm.split()[0], v)
        # realised invisible perturbations: identical probe vectors, different targets
        key = {}
        for i in range(n):
            key.setdefault(tuple(np.round(X[fam][i], 6)), []).append(i)
        coll = [g for g in key.values() if len(g) > 1]
        diff = sum(1 for g in coll if any(np.ptp(Y[g, j]) > 1e-9 for j in range(4)))
        line += "| probe-identical groups %d, with different targets %d" % (len(coll), diff)
        print(line)
    json.dump(res, open(DIR + "b3_probespan_out.json", "w"), indent=0)
