# SCRIPT: R2_FEEDBACK_EYES
# Back-reaction as the exact linear walk recursion (r2_lib.feedback), depth D = ceil(ln k), reach s = u, window u* = sqrt(kN),
# coupling beta = 1/(u * abar) (so a mark that stays the whole window gains a factor about e from its neighbours).
# Per set: (i) per-depth push/pull sums: orientation per depth  O_l = (sum R^(l) - sum L^(l)) / (sum R^(l) + sum L^(l));
# forward slide and backward slide (= forward slide of the mirror image); (ii) witness rho^2 of the even feedback readout
# E_fb(t) = sum_l (R^(l) + L^(l))(t) against the window count a_t, and of the depth-1 part alone; (iii) the same on the nulls.
# Depth 0 is the plain pair count: its orientation must be exactly 0 (push = pull) - a check that can fail.
# Usage: python3 r2_feedback_eyes.py PART (0..3)
import sys, math, json, time
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2")
from r2_lib import *


def fb_eyes(A, nsamp=500):
    A = sorted(A); k = len(A); N = A[-1] + 1
    u = int(round(math.sqrt(k * N))); abar = k * u / (N + u - 1)
    D = int(math.ceil(math.log(k))); beta = 1.0 / (u * max(1.0, abar))
    ts = sample_ts(N, u, nsamp)
    R, L, ser = feedback(A, u, u, D, beta=beta, sample=ts)
    Rb, Lb, _ = feedback(mirror(A), u, u, D, beta=beta)
    R = np.array(R, float); L = np.array(L, float); Rb = np.array(Rb, float); Lb = np.array(Lb, float)
    O = ((R - L) / np.maximum(1e-300, R + L)).tolist()
    Ob = ((Rb - Lb) / np.maximum(1e-300, Rb + Lb)).tolist()
    keys = sorted(ser)
    a = np.array([ser[t][0] for t in keys], float)
    Rs = np.array([ser[t][1] for t in keys]); Ls = np.array([ser[t][2] for t in keys])
    Efb = (Rs + Ls).sum(1); E1 = (Rs + Ls)[:, 1] if D >= 1 else Efb; Sfb = (Rs - Ls).sum(1)
    return dict(k=k, N=N, u=u, D=D, orient_depth=O, orient_depth_backward=Ob,
                depth_share=((R + L) / (R + L).sum()).tolist(),
                rho2_fb=rho2(a, Efb), rho2_fb_depth1=rho2(a, E1), rho2_fb_depth0=rho2(a, (Rs + Ls)[:, 0]),
                orient_fb_series=float(np.corrcoef(a, Sfb)[0, 1]) if Sfb.std() > 0 else 0.0)


if __name__ == "__main__":
    part = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    rng = np.random.default_rng(200 + part)
    D = datasets()
    for p in (61, 101):
        S, v = singer2(p)
        units = [l for l in range(2, v) if math.gcd(l, v) == 1]
        for lam in rng.choice(units, 4, replace=False).tolist():
            Dl = sorted(lam * x % v for x in S); kp = int(round(0.8 * (p + 1)))
            D.append(("short%d_x%d" % (p, lam), "shortest", shortest_window(Dl, v, kp)[0]))
    D = [d for i, d in enumerate(D) if i % 4 == part]
    out = []; t0 = time.time()
    for name, kind, A in D:
        e = fb_eyes(A); e.update(name=name, kind=kind); out.append(e)
        r = fb_eyes(random_matched(A, rng)); r.update(name=name + "_random", kind="random_matched", parent_kind=kind); out.append(r)
        print("%-18s %-9s k=%5d D=%d | orient depth0 %+.1e depth1 %+.3f depth2 %+.3f (backward depth1 %+.3f) | rho2 fb %.2f d1 %.2f d0 %.2f | random: rho2 fb %.2f d1 %+.3f | %.0fs"
              % (name, kind, e["k"], e["D"], e["orient_depth"][0], e["orient_depth"][1], e["orient_depth"][2] if e["D"] >= 2 else float("nan"),
                 e["orient_depth_backward"][1], e["rho2_fb"], e["rho2_fb_depth1"], e["rho2_fb_depth0"], r["rho2_fb"], r["orient_depth"][1], time.time() - t0), flush=True)
    json.dump(out, open("/home/claude/bb/true_r2/r2_feedback_out_%d.json" % part, "w"), indent=0, default=float)
