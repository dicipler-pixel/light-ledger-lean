# SCRIPT: B3_CLOSURE
# Attack on the order-4 residual (R4 = K4 minus a binomial closure, records slightly above their gap-shuffles).
# Written before running - the claim breaks if the order-4 excess is explained once the comparison is made at the SAME
# Fano factor F without any closure formula:
#  (1) Fitted closure: 200 gap-shuffles per set; regress K4 (and K3) on F across those shuffles (straight line); the set's
#      residual against the fitted line, in units of the shuffles' residual spread. No binomial formula used.
#  (2) Matched-F regular null: jittered lattices (marks at i*g plus uniform jitter of width w*g, ends kept, same k and N),
#      w tuned so that F matches the set's F at the same u; 30 draws at the matched w; z of the set's K4 against them.
# If both z's sit near 0, the order-4 "pair-free" content is what any equally regular set has: inherited, not four-point.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1"); sys.path.insert(0, "/home/claude/bb/true_r3")
from r3_moments import readings, gshuffle
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import load_records

rng = np.random.default_rng(55)


def jitter_lattice(k, N, w):
    g = (N - 1) / (k - 1)
    x = np.arange(k) * g + (rng.random(k) - 0.5) * w * g
    x[0] = 0; x[-1] = N - 1
    x = np.clip(np.round(x), 0, N - 1).astype(int)
    x = np.unique(x)
    while len(x) < k:  # refill collisions
        x = np.unique(np.concatenate([x, rng.integers(1, N - 1, k - len(x))]))
    return sorted(x.tolist())


rec = load_records()
sets = [("optimal", rec[k]) for k in range(12, 29) if k in rec] + [("record", rec[k]) for k in sorted(rec) if 29 <= k <= 400][::3]
res = []
for fam, A in sets:
    k = len(A); N = A[-1] + 1; u = int(round(N ** 0.75))
    own = readings(A, u)
    sh = [readings(gshuffle(A, rng), u) for _ in range(200)]
    F = np.array([s["F"] for s in sh]); K3 = np.array([s["K3"] for s in sh]); K4 = np.array([s["K4"] for s in sh])
    zf = {}
    for nm, K in (("K3", K3), ("K4", K4)):
        b = np.polyfit(F, K, 1); r = K - np.polyval(b, F)
        zf[nm] = float((own[nm] - np.polyval(b, own["F"])) / r.std())
    # matched-F jittered lattice
    ws = np.concatenate([np.linspace(0.0, 3.0, 16), np.linspace(3.5, 30.0, 20)]); Fw = []
    for w in ws:
        Fw.append(np.mean([readings(jitter_lattice(k, N, w), u)["F"] for _ in range(6)]))
    w = ws[int(np.argmin(np.abs(np.array(Fw) - own["F"])))]
    jl = [readings(jitter_lattice(k, N, w), u) for _ in range(30)]
    zj = {nm: float((own[nm] - np.mean([x[nm] for x in jl])) / np.std([x[nm] for x in jl])) for nm in ("K3", "K4", "F")}
    res.append(dict(fam=fam, k=k, F=own["F"], z_fit_K3=zf["K3"], z_fit_K4=zf["K4"], w=float(w), z_jl_F=zj["F"], z_jl_K3=zj["K3"], z_jl_K4=zj["K4"]))
for fam in ("optimal", "record"):
    rr = [r for r in res if r["fam"] == fam]
    for key in ("z_fit_K3", "z_fit_K4", "z_jl_F", "z_jl_K3", "z_jl_K4"):
        z = np.array([r[key] for r in rr])
        print("%-8s n=%2d %-9s median %+.2f  above 0 in %2d  above +2 in %d  below -2 in %d" % (fam, len(rr), key, np.median(z), (z > 0).sum(), (z > 2).sum(), (z < -2).sum()))
json.dump(res, open("/home/claude/bb/true_r3_break/b3_closure_out.json", "w"), indent=0)
