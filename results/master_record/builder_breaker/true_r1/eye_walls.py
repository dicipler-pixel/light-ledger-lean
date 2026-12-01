# SCRIPT: EYE_WALLS
# Eye 2-5: the weight across the bubble wall, in several variants, on every data set.
# Window I_t = [t, t+u-1]; reach s (default s = u//2). H = short-lag kernel H_xy = 1(0<|x-y|<s) on the marks.
#   WA(t)  coordinate-projector wall weight ||P H (1-P)||_F^2 = #{x in I_t, y not in I_t, |x-y|<s}   (2nd order)
#   WB(t)  rank-one bubble state psi_t = uniform on marks in I_t:  E_B = ||Hpsi||^2 - <psi|H|psi>^2     (3rd order)
#   WBo(t) the part of ||Hpsi||^2 carried by marks OUTSIDE the bubble: (1/a) sum_{z not in I} n_z^2  (3rd order)
#   WC(t)  phase-turned rank-one state psi_t ~ sum_{x in I} exp(2 pi i x/u)|x>, same E_B formula       (3rd order)
#   WI(t)  inner wall: pairs inside I_t on opposite sides of its midpoint                              (2nd order)
#   WN(t)  nested bubble: pairs (x in I_t, y in shell J_t minus I_t), shell = u//2 each side           (2nd order)
# For each: mean over t, correlation with the window count a_t, and the witness efficiency rho^2
# (the reverse Cauchy-Schwarz V >= Cov(a,W)^2/Var(W) recovers exactly rho^2 of the variance V).
# Also the B208 reading: tau_t = <psi_t|H|psi_t>, step angle theta_t, ratio |dtau| / (sin(2 theta) sqrt(E_B) + sin^2(theta) * spread)
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1")
from wall_lib import *


def per_window(A, u, s=None, tstride=1):
    A = np.asarray(sorted(A), dtype=np.int64)
    N = int(A[-1]) + 1
    if s is None:
        s = max(2, u // 2)
    h = max(1, u // 2)
    ts = np.arange(-(u - 1), N, tstride)
    rows = []
    for t in ts:
        lo, hi = t, t + u - 1
        iL = np.searchsorted(A, lo, "left"); iR = np.searchsorted(A, hi, "right")
        ins = A[iL:iR]
        a = len(ins)
        # marks within reach s of the bubble
        jL = np.searchsorted(A, lo - s + 1, "left"); jR = np.searchsorted(A, hi + s - 1, "right")
        near = A[jL:jR]
        out_mask = (near < lo) | (near > hi)
        outs = near[out_mask]
        WA = 0
        if a and len(outs):
            dd = np.abs(ins[:, None] - outs[None, :])
            WA = int(np.sum(dd < s))
        # inner wall and nested shell
        mid = lo + u / 2.0
        WI = int(np.sum(ins < mid)) * int(np.sum(ins >= mid))
        sh = int(np.sum((A >= lo - h) & (A < lo))) + int(np.sum((A > hi) & (A <= hi + h)))
        WN = a * sh
        if a == 0:
            rows.append((t, a, WA, 0.0, 0.0, 0.0, WI, WN, 0.0, 0.0)); continue
        # rank-one states, real and phase-turned
        M = (np.abs(near[:, None] - ins[None, :]) < s) & (near[:, None] != ins[None, :])  # rows z (near), cols x (inside)
        n = M.sum(1).astype(float)
        inside_z = ~out_mask
        Hpsi2 = (n * n).sum() / a
        tau = n[inside_z].sum() / a
        WB = Hpsi2 - tau * tau
        WBo = (n[out_mask] ** 2).sum() / a
        ph = np.exp(2j * np.pi * ins / u)
        m = (M * ph[None, :]).sum(1)
        HpsiC = (np.abs(m) ** 2).sum() / a
        tauC = (np.conj(ph) * m[inside_z]).sum().real / a
        WC = HpsiC - tauC * tauC
        rows.append((t, a, WA, WB, WBo, WC, WI, WN, tau, Hpsi2))
    return np.array(rows, dtype=float), N, s


def stats(R):
    a = R[:, 1]
    out = {}
    names = ["WA", "WB", "WBo", "WC", "WI", "WN"]
    for j, nm in enumerate(names, start=2):
        w = R[:, j]
        if np.std(w) == 0 or np.std(a) == 0:
            out[nm] = dict(mean=float(w.mean()), rho=float("nan")); continue
        rho = float(np.corrcoef(a, w)[0, 1])
        out[nm] = dict(mean=float(w.mean()), rho=rho, rho2=rho * rho, cv=float(np.std(w) / max(1e-12, w.mean())))
    return out


def b208_reading(A, u, s):
    """Discrete offset speed limit along the slide, on the rank-one bubble states (exact derivation in BUILD 5.3)."""
    A = np.asarray(sorted(A), dtype=np.int64)
    N = int(A[-1]) + 1
    k = len(A)
    idx = {int(x): i for i, x in enumerate(A)}
    H = (np.abs(A[:, None] - A[None, :]) < s) & (A[:, None] != A[None, :])
    H = H.astype(float)
    ev = np.linalg.eigvalsh(H)
    spread = ev[-1] - ev[0]
    worst = 0.0; viol = 0; steps = 0; ratios = []
    prev = None
    for t in range(-(u - 1), N):
        ins = A[(A >= t) & (A <= t + u - 1)]
        if len(ins) == 0:
            prev = None; continue
        psi = np.zeros(k); psi[[idx[int(x)] for x in ins]] = 1 / math.sqrt(len(ins))
        if prev is not None and not np.allclose(prev, psi):
            ov = abs(prev @ psi); ov = min(1.0, ov)
            th = math.acos(ov)
            Hp = H @ prev
            tau0 = prev @ Hp; tau1 = psi @ (H @ psi)
            EB = Hp @ Hp - tau0 * tau0
            bound = math.sin(2 * th) * math.sqrt(max(EB, 0)) + math.sin(th) ** 2 * spread
            r = abs(tau1 - tau0) / bound if bound > 0 else 0.0
            ratios.append(r); steps += 1
            if r > 1 + 1e-9:
                viol += 1
            first = abs(tau1 - tau0) / (2 * th * math.sqrt(EB)) if EB > 0 and th > 0 else 0.0
            worst = max(worst, first)
        prev = psi
    return dict(steps=steps, violations=viol, max_ratio=float(max(ratios) if ratios else 0),
                median_ratio=float(np.median(ratios) if ratios else 0), max_first_order_ratio=worst)


def datasets():
    D = []
    for k, A in exact_optima().items():
        D.append(("optimal", k, A))
    for k, L, A in load_records():
        if 29 <= k <= 361:
            D.append(("record", k, A))
    for q in (31, 61, 101):
        S, v = singer(q)
        D.append(("singer_cut", q + 1, best_cut(S, v)))
        lam = 2 if math.gcd(2, v) == 1 else 3
        D.append(("singer_dil%d" % lam, q + 1, best_cut(dilate(S, v, lam), v)))
    for q in (31, 61):
        B, m = bose(q)
        D.append(("bose_cut", q, best_cut(B, m)))
    for p in (31, 61):
        D.append(("welch_costas", p - 1, welch_costas_sidon(p)))
    rng = np.random.default_rng(7)
    for (k, N) in ((30, 900), (60, 3600)):
        D.append(("random_k_subset", k, random_subset(N, k, rng)))
    return D


if __name__ == "__main__":
    out = []
    for name, k, A in datasets():
        N = A[-1] + 1
        for lab, u in (("sqrtN", int(round(math.sqrt(N)))), ("u*", int(round(math.sqrt(k * N))))):
            stride = max(1, (N + u) // 6000)
            R, N, s = per_window(A, u, tstride=stride)
            st = stats(R)
            row = dict(set=name, k=k, N=N, u=u, ulab=lab, s=s, stride=stride, **{kk: v for kk, v in st.items()})
            if k <= 120 and lab == "sqrtN":
                row["b208"] = b208_reading(A, u, s)
            out.append(row)
    json.dump(out, open("/home/claude/bb/true_r1/eye_walls_out.json", "w"), indent=0)
    for r in out:
        print("%-14s k=%4d u=%6d %-5s" % (r["set"], r["k"], r["u"], r["ulab"]),
              " ".join("%s:rho2=%.2f" % (nm, r[nm].get("rho2", float("nan"))) for nm in ["WA", "WB", "WBo", "WC", "WI", "WN"]),
              ("B208 viol=%d maxr=%.2f med=%.2f first=%.2f" % (r["b208"]["violations"], r["b208"]["max_ratio"], r["b208"]["median_ratio"], r["b208"]["max_first_order_ratio"])) if "b208" in r else "")
